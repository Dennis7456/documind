import os
import sys
# DON\"T CHANGE THIS !!!
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from flask import Flask, send_from_directory
from flask_cors import CORS
from src.models.user import db, User
from src.models.document import Document, DocumentChunk
from src.models.subscription import SubscriptionPlan, UserSubscription, PaymentMethod
from src.routes.user import user_bp
from src.routes.auth import auth_bp, mail
from src.routes.document import document_bp
from src.routes.ai import ai_bp
from src.routes.payment import payment_bp
from src.routes.training import training_bp
from flask_login import LoginManager

app = Flask(__name__, static_folder=os.path.join(os.path.dirname(__file__), 'static'))
app.config['SECRET_KEY'] = 'asdf#FGSgvasgf$5$WGT'

# Enable CORS for all routes
CORS(app)

# Flask-Mail configuration
app.config['MAIL_SERVER'] = 'smtp.googlemail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = os.environ.get('EMAIL_USER')
app.config['MAIL_PASSWORD'] = os.environ.get('EMAIL_PASS')
mail.init_app(app)

# Flask-Login configuration
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'auth.login'

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

app.register_blueprint(user_bp, url_prefix='/api')
app.register_blueprint(auth_bp, url_prefix='/api/auth')
app.register_blueprint(document_bp, url_prefix='/api/documents')
app.register_blueprint(ai_bp, url_prefix='/api/ai')
app.register_blueprint(payment_bp, url_prefix='/api/payment')
app.register_blueprint(training_bp, url_prefix='/api/training')

# Database configuration
app.config['SQLALCHEMY_DATABASE_URI'] = f"sqlite:///{os.path.join(os.path.dirname(__file__), 'database', 'app.db')}"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db.init_app(app)
with app.app_context():
    db.create_all()
    
    # Create default subscription plans if they don't exist
    if SubscriptionPlan.query.count() == 0:
        plans = [
            SubscriptionPlan(
                name='Basic',
                description='Perfect for individuals getting started',
                price=0.0,
                max_documents=5,
                max_queries_per_month=50,
                max_file_size_mb=5,
                stripe_price_id='price_basic'
            ),
            SubscriptionPlan(
                name='Pro',
                description='Ideal for professionals and small teams',
                price=29.99,
                max_documents=50,
                max_queries_per_month=500,
                max_file_size_mb=25,
                stripe_price_id='price_pro'
            ),
            SubscriptionPlan(
                name='Enterprise',
                description='For large organizations with advanced needs',
                price=99.99,
                max_documents=500,
                max_queries_per_month=5000,
                max_file_size_mb=100,
                stripe_price_id='price_enterprise'
            )
        ]
        for plan in plans:
            db.session.add(plan)
        db.session.commit()

@app.route('/', defaults={'path': ''})
@app.route('/<path:path>')
def serve(path):
    static_folder_path = app.static_folder
    if static_folder_path is None:
            return "Static folder not configured", 404

    if path != "" and os.path.exists(os.path.join(static_folder_path, path)):
        return send_from_directory(static_folder_path, path)
    else:
        index_path = os.path.join(static_folder_path, 'index.html')
        if os.path.exists(index_path):
            return send_from_directory(static_folder_path, 'index.html')
        else:
            return "index.html not found", 404


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)

