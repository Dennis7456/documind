from src.models.user import db
from datetime import datetime

class SubscriptionPlan(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text)
    price = db.Column(db.Float, nullable=False)  # Price in dollars
    currency = db.Column(db.String(3), default='USD')
    billing_interval = db.Column(db.String(20), default='month')  # month, year
    max_documents = db.Column(db.Integer, default=10)
    max_queries_per_month = db.Column(db.Integer, default=100)
    max_file_size_mb = db.Column(db.Integer, default=10)
    stripe_price_id = db.Column(db.String(255))  # Stripe price ID
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f'<SubscriptionPlan {self.name}>'

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'description': self.description,
            'price': self.price,
            'currency': self.currency,
            'billing_interval': self.billing_interval,
            'max_documents': self.max_documents,
            'max_queries_per_month': self.max_queries_per_month,
            'max_file_size_mb': self.max_file_size_mb,
            'is_active': self.is_active
        }

class UserSubscription(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    plan_id = db.Column(db.Integer, db.ForeignKey('subscription_plan.id'), nullable=False)
    stripe_subscription_id = db.Column(db.String(255))
    stripe_customer_id = db.Column(db.String(255))
    status = db.Column(db.String(50), default='active')  # active, canceled, past_due, etc.
    current_period_start = db.Column(db.DateTime)
    current_period_end = db.Column(db.DateTime)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Usage tracking
    documents_used = db.Column(db.Integer, default=0)
    queries_used_this_month = db.Column(db.Integer, default=0)
    last_usage_reset = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationships
    plan = db.relationship('SubscriptionPlan', backref='subscriptions')
    user = db.relationship('User', backref='subscription')

    def __repr__(self):
        return f'<UserSubscription {self.user_id}:{self.plan_id}>'

    def to_dict(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'plan': self.plan.to_dict() if self.plan else None,
            'status': self.status,
            'current_period_start': self.current_period_start.isoformat() if self.current_period_start else None,
            'current_period_end': self.current_period_end.isoformat() if self.current_period_end else None,
            'documents_used': self.documents_used,
            'queries_used_this_month': self.queries_used_this_month,
            'usage_limits': {
                'max_documents': self.plan.max_documents if self.plan else 0,
                'max_queries_per_month': self.plan.max_queries_per_month if self.plan else 0,
                'max_file_size_mb': self.plan.max_file_size_mb if self.plan else 0
            }
        }

    def can_upload_document(self):
        return self.documents_used < self.plan.max_documents if self.plan else False

    def can_make_query(self):
        return self.queries_used_this_month < self.plan.max_queries_per_month if self.plan else False

    def increment_document_usage(self):
        self.documents_used += 1
        db.session.commit()

    def increment_query_usage(self):
        self.queries_used_this_month += 1
        db.session.commit()

class PaymentMethod(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    stripe_payment_method_id = db.Column(db.String(255), nullable=False)
    card_brand = db.Column(db.String(50))
    card_last4 = db.Column(db.String(4))
    card_exp_month = db.Column(db.Integer)
    card_exp_year = db.Column(db.Integer)
    is_default = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f'<PaymentMethod {self.user_id}:{self.card_last4}>'

    def to_dict(self):
        return {
            'id': self.id,
            'card_brand': self.card_brand,
            'card_last4': self.card_last4,
            'card_exp_month': self.card_exp_month,
            'card_exp_year': self.card_exp_year,
            'is_default': self.is_default,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }

