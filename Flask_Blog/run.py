from flaskblog import create_app

app = create_app()

if __name__ == '__main__':
    app.run(debug=True)


# from flaskblog import app, db
# from flaskblog.models import User, Post

# ctx = app.app_context()
# ctx.push()

# db.create_all()