import customtkinter as ctk


import customtkinter as ctk

ctk.set_appearance_mode("dark")

def validar_login(): 
    usuario = campo_usuario.get()
    senha = campo_senha.get()

    if usuario == "hoelito" and senha == "123456":
        resultado_login.configure(text="Login bem-sucedido!", text_color="green")
    else:
        resultado_login.configure(text="Usuário ou senha incorretos!", text_color="red")

app = ctk.CTk()
app.title("Sistema de Login")
app.geometry("400x450") # Aumentei um pouco a altura para caber tudo

# Usuário
label_usuario = ctk.CTkLabel(app, text="Usuário")
label_usuario.pack(pady=(10, 0))

campo_usuario = ctk.CTkEntry(app, placeholder_text="Digite seu usuário")
campo_usuario.pack(pady=10)

# Senha
label_senha = ctk.CTkLabel(app, text="Senha")
label_senha.pack(pady=(10, 0))

campo_senha = ctk.CTkEntry(app, placeholder_text="Digite sua senha", show="*")
campo_senha.pack(pady=10)

# Botão
botao_login = ctk.CTkButton(app, text="Login", command=validar_login)
botao_login.pack(pady=20)

# Feedback
resultado_login = ctk.CTkLabel(app, text="")
resultado_login.pack(pady=10)

app.mainloop()

