from flask import Flask , render_template , redirect , url_for , request , flash
from flask_sqlalchemy import SQLAlchemy
from flask_bcrypt import Bcrypt
from flask_login import login_required , logout_user , LoginManager , UserMixin , current_user
