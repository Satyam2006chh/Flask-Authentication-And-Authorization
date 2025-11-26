from flask import Flask , render_template , redirect , url_for , request , flash
from flask_sqlalchemy import SQLAlchemy
from flask_bcrypt import Bcrypt
from flask_login import login_required , logout_user , LoginManager , UserMixin , current_user

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = sqlite:///users.db
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db  = SQLAlchemy(app)
# here above we r connecting the db to our flask app
bcrypt = Bcrypt(app)

login_manager = LoginManager()
login_manager.login_view = 'login'
login_manager.init_app(app)

class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    mobile = db.Column(db.String(20), nullable=False)
    role = db.Column(db.String(50), nullable=False)

    # setting the pwd function 
    def set_password(self,password):
        self.password_hash = bcrypt.generate_password_hash(password)
    
    # here making the function to check the password
    def check_password(self,password):
        return bcrypt.check_password_hash(self.password_hash , password)

with app.app_context():
    db.create_all()


@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

