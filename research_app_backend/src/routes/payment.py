from flask import Blueprint, request, jsonify
import stripe
import os
import logging
from src.models.user import db
from src.models.subscription import SubscriptionPlan, UserSubscription, PaymentMethod
from datetime import datetime, timedelta

payment_bp = Blueprint("payment", __name__)
logger = logging.getLogger(__name__)

# Configure Stripe
stripe.api_key = os.environ.get('STRIPE_SECRET_KEY', 'sk_test_...')  # Use test key for development

@payment_bp.route("/plans", methods=["GET"])
def get_subscription_plans():
    """Get all available subscription plans."""
    try:
        plans = SubscriptionPlan.query.filter_by(is_active=True).all()
        return jsonify({
            "plans": [plan.to_dict() for plan in plans]
        }), 200
    except Exception as e:
        logger.error(f"Error getting subscription plans: {e}")
        return jsonify({"message": "Error retrieving plans"}), 500

@payment_bp.route("/create-payment-intent", methods=["POST"])
def create_payment_intent():
    """Create a Stripe payment intent for one-time payments."""
    try:
        data = request.get_json()
        amount = data.get('amount')  # Amount in cents
        currency = data.get('currency', 'usd')

        if not amount:
            return jsonify({"message": "Amount is required"}), 400

        intent = stripe.PaymentIntent.create(
            amount=amount,
            currency=currency,
            metadata={'user_id': '1'}  # TODO: Get from current user
        )

        return jsonify({
            "client_secret": intent.client_secret,
            "payment_intent_id": intent.id
        }), 200

    except Exception as e:
        logger.error(f"Error creating payment intent: {e}")
        return jsonify({"message": "Error creating payment intent"}), 500

@payment_bp.route("/create-subscription", methods=["POST"])
def create_subscription():
    """Create a Stripe subscription for recurring payments."""
    try:
        data = request.get_json()
        plan_id = data.get('plan_id')
        payment_method_id = data.get('payment_method_id')
        user_id = 1  # TODO: Get from current user

        if not plan_id or not payment_method_id:
            return jsonify({"message": "Plan ID and payment method are required"}), 400

        # Get the subscription plan
        plan = SubscriptionPlan.query.get(plan_id)
        if not plan:
            return jsonify({"message": "Invalid plan"}), 400

        # Create or get Stripe customer
        customer = stripe.Customer.create(
            email="user@example.com",  # TODO: Get from current user
            metadata={'user_id': str(user_id)}
        )

        # Attach payment method to customer
        stripe.PaymentMethod.attach(
            payment_method_id,
            customer=customer.id
        )

        # Set as default payment method
        stripe.Customer.modify(
            customer.id,
            invoice_settings={'default_payment_method': payment_method_id}
        )

        # Create subscription
        subscription = stripe.Subscription.create(
            customer=customer.id,
            items=[{'price': plan.stripe_price_id}],
            default_payment_method=payment_method_id,
            expand=['latest_invoice.payment_intent']
        )

        # Save subscription to database
        user_subscription = UserSubscription(
            user_id=user_id,
            plan_id=plan_id,
            stripe_subscription_id=subscription.id,
            stripe_customer_id=customer.id,
            status=subscription.status,
            current_period_start=datetime.fromtimestamp(subscription.current_period_start),
            current_period_end=datetime.fromtimestamp(subscription.current_period_end)
        )
        db.session.add(user_subscription)
        db.session.commit()

        return jsonify({
            "subscription_id": subscription.id,
            "status": subscription.status,
            "client_secret": subscription.latest_invoice.payment_intent.client_secret if subscription.latest_invoice.payment_intent else None
        }), 200

    except Exception as e:
        logger.error(f"Error creating subscription: {e}")
        return jsonify({"message": f"Error creating subscription: {str(e)}"}), 500

@payment_bp.route("/payment-methods", methods=["GET"])
def get_payment_methods():
    """Get user's saved payment methods."""
    try:
        user_id = 1  # TODO: Get from current user
        payment_methods = PaymentMethod.query.filter_by(user_id=user_id).all()
        
        return jsonify({
            "payment_methods": [pm.to_dict() for pm in payment_methods]
        }), 200

    except Exception as e:
        logger.error(f"Error getting payment methods: {e}")
        return jsonify({"message": "Error retrieving payment methods"}), 500

@payment_bp.route("/payment-methods", methods=["POST"])
def add_payment_method():
    """Add a new payment method."""
    try:
        data = request.get_json()
        payment_method_id = data.get('payment_method_id')
        user_id = 1  # TODO: Get from current user

        if not payment_method_id:
            return jsonify({"message": "Payment method ID is required"}), 400

        # Get payment method details from Stripe
        payment_method = stripe.PaymentMethod.retrieve(payment_method_id)
        
        if payment_method.type != 'card':
            return jsonify({"message": "Only card payment methods are supported"}), 400

        # Save to database
        pm = PaymentMethod(
            user_id=user_id,
            stripe_payment_method_id=payment_method_id,
            card_brand=payment_method.card.brand,
            card_last4=payment_method.card.last4,
            card_exp_month=payment_method.card.exp_month,
            card_exp_year=payment_method.card.exp_year,
            is_default=False  # TODO: Handle default logic
        )
        db.session.add(pm)
        db.session.commit()

        return jsonify({
            "message": "Payment method added successfully",
            "payment_method": pm.to_dict()
        }), 200

    except Exception as e:
        logger.error(f"Error adding payment method: {e}")
        return jsonify({"message": "Error adding payment method"}), 500

@payment_bp.route("/subscription", methods=["GET"])
def get_user_subscription():
    """Get current user's subscription details."""
    try:
        user_id = 1  # TODO: Get from current user
        subscription = UserSubscription.query.filter_by(user_id=user_id).first()
        
        if not subscription:
            return jsonify({"message": "No active subscription"}), 404

        return jsonify({
            "subscription": subscription.to_dict()
        }), 200

    except Exception as e:
        logger.error(f"Error getting user subscription: {e}")
        return jsonify({"message": "Error retrieving subscription"}), 500

@payment_bp.route("/subscription/cancel", methods=["POST"])
def cancel_subscription():
    """Cancel user's subscription."""
    try:
        user_id = 1  # TODO: Get from current user
        subscription = UserSubscription.query.filter_by(user_id=user_id).first()
        
        if not subscription:
            return jsonify({"message": "No active subscription"}), 404

        # Cancel in Stripe
        stripe.Subscription.modify(
            subscription.stripe_subscription_id,
            cancel_at_period_end=True
        )

        # Update in database
        subscription.status = 'canceled'
        db.session.commit()

        return jsonify({
            "message": "Subscription canceled successfully"
        }), 200

    except Exception as e:
        logger.error(f"Error canceling subscription: {e}")
        return jsonify({"message": "Error canceling subscription"}), 500

@payment_bp.route("/webhook", methods=["POST"])
def stripe_webhook():
    """Handle Stripe webhooks."""
    payload = request.get_data()
    sig_header = request.headers.get('Stripe-Signature')
    endpoint_secret = os.environ.get('STRIPE_WEBHOOK_SECRET')

    try:
        event = stripe.Webhook.construct_event(
            payload, sig_header, endpoint_secret
        )
    except ValueError:
        logger.error("Invalid payload")
        return jsonify({"error": "Invalid payload"}), 400
    except stripe.error.SignatureVerificationError:
        logger.error("Invalid signature")
        return jsonify({"error": "Invalid signature"}), 400

    # Handle the event
    if event['type'] == 'invoice.payment_succeeded':
        # Handle successful payment
        invoice = event['data']['object']
        logger.info(f"Payment succeeded for invoice: {invoice['id']}")
        
    elif event['type'] == 'invoice.payment_failed':
        # Handle failed payment
        invoice = event['data']['object']
        logger.warning(f"Payment failed for invoice: {invoice['id']}")
        
    elif event['type'] == 'customer.subscription.updated':
        # Handle subscription updates
        subscription = event['data']['object']
        logger.info(f"Subscription updated: {subscription['id']}")
        
    else:
        logger.info(f"Unhandled event type: {event['type']}")

    return jsonify({"status": "success"}), 200

