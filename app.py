from flask import Flask, render_template, request, redirect, url_for, session
import json
import os

app = Flask(__name__)
app.secret_key = "chave_super_secreta"  # Necessária para usar sessões

SENHA_MESTRE = "0311"
ARQUIVO_USUARIOS = "usuarios.json"

def carregar_usuarios():
    if os.path.exists(ARQUIVO_USUARIOS):
        with open(ARQUIVO_USUARIOS, "r") as f:
            return json.load(f)
    return {}

def salvar_usuarios(usuarios):
    with open(ARQUIVO_USUARIOS, "w") as f:
        json.dump(usuarios, f)

@app.route("/", methods=["GET", "POST"])
def senha_mestre():
    if request.method == "POST":
        senha = request.form.get("senha")
        if senha == SENHA_MESTRE:
            if "usuario" in session:
                return redirect(url_for("home"))
            else:
                return redirect(url_for("cadastro"))
        else:
            return render_template("login.html", erro="Senha incorreta.")
    return render_template("login.html")

@app.route("/cadastro", methods=["GET", "POST"])
def cadastro():
    if request.method == "POST":
        email = request.form.get("email")
        senha = request.form.get("senha")
        usuarios = carregar_usuarios()

        if email in usuarios:
            return render_template("cadastro.html", erro="Este e-mail já está cadastrado.")

        usuarios[email] = senha
        salvar_usuarios(usuarios)
        session["usuario"] = email
        return redirect(url_for("home"))
    
    return render_template("cadastro.html")

@app.route("/home")
def home():
    if "usuario" in session:
        return render_template("home.html", usuario=session["usuario"])
    return redirect(url_for("senha_mestre"))

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("senha_mestre"))

@app.route("/login_usuario", methods=["GET", "POST"])
def login_usuario():
    if request.method == "POST":
        email = request.form.get("email")
        senha = request.form.get("senha")
        usuarios = carregar_usuarios()

        if email in usuarios and usuarios[email] == senha:
            session["usuario"] = email
            return redirect(url_for("home"))
        else:
            return render_template("login_usuario.html", erro="E-mail ou senha incorretos.")
    
    return render_template("login_usuario.html")
    
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)