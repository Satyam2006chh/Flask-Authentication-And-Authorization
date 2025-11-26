from flask import Flask , render_template , redirect , url_for , request , flash
from flask_sqlalchemy import SQLAlchemy
from flask_bcrypt import Bcrypt
from flask_login import login_required , logout_user , LoginManager , UserMixin , current_user, login_user

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///users.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["SECRET_KEY"] = "1234"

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

# now making the routes
@app.route("/")
def home():
    return render_template("index.html")

@app.route("/register" , methods = ["GET","POST"])
def register():
    if request.method == "POST":
        name = request.form.get("name")
        email = request.form.get("email")
        password = request.form.get("password")
        confirm_password = request.form.get("confirm_password")
        mobile = request.form.get("mobile")
        role = request.form.get("role")
        # now cheking thr basic things 
        if password != confirm_password:
            flash("Passwords does not match","danger")
            return redirect(url_for('register'))
        if User.query.filter_by(email = email).first():
            flash("Email already exist inside the db","danger")
            return redirect(url_for('register'))
        new_user = User(name = name , email = email , mobile = mobile , role = role)
        new_user.set_password(password)
        db.session.add(new_user)
        db.session.commit()
        flash("Registration completed successfully","success")
        return redirect(url_for('login'))
    return render_template("register.html")

# here is our login view
@app.route("/login", methods=["GET","POST"])
def login():
    if request.method == "POST":
        role = request.form.get("role")
        email = request.form.get("email")
        password = request.form.get("password")

        user = User.query.filter_by(email=email, role=role).first()

        if user and user.check_password(password):
            login_user(user)
            flash("Login successful!", "success")
            return redirect(url_for("dashboard"))
        else:
            flash("Invalid credentials", "danger")
            return redirect(url_for("login"))  # only for wrong creds

    return render_template("login.html")  # ← GET request DOES NOT REDIRECT


@app.route("/dashboard")
@login_required
def dashboard():
    return render_template("dashboard.html")

@app.route("/profile")
@login_required
def profile():
    return render_template("profile.html")


@app.route("/logout")
@login_required
def logout():
    logout_user()
    flash("Logged out successfully!", "info")
    return redirect(url_for("login"))


if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)