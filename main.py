import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
from ollama import Client
model = None
def Generate(inputbox):
    try:
        global client

        text = inputbox.get("1.0", "end-1c")

        response = client.chat(
            model=llm,
            messages=[
                {
                    "role": "user",
                    "content": text
                }
            ]
        )

        LLMresponse.delete("1.0", tk.END)
        LLMresponse.insert(
        tk.END,
        response["message"]["content"]
    )
    except Exception as e:
        messagebox.showerror("Error", f"Failed to generate response:\n{e}")
client = None

def SetServer(serverURL):
    global client
    global model

    if not serverURL.startswith(("http://", "https://")):
        serverURL = "http://" + serverURL

    try:
        client = Client(host=serverURL)

        models = client.list()
        model = models["models"] if isinstance(models, dict) else models.models

        model_names = []
        for item in model:
            if isinstance(item, dict):
                name = item.get("name") or item.get("model")
            else:
                name = getattr(item, "model", None) or getattr(item, "name", None)
            if name:
                model_names.append(name)

        LLMsel.configure(values=model_names)
        LLMsel.set(model_names[0] if model_names else "")
        SetLLM()

        messagebox.showinfo("Connection Successful", f"Connected to Ollama server at {serverURL}")

    except Exception as e:
        messagebox.showerror("Connection Error", f"Failed to connect to Ollama server:\n{e}")
llm = None

def SetLLM():
    global llm
    llm = LLMsel.get()


root=tk.Tk()
root.geometry("500x550")
root.title("Ollama Local LLM Access")
LLMresponse=tk.Text(root, height=12, width=50, font=("Arial", 12))
LLMresponse.pack(padx=20)
UserPrompt = tk.Text(root, height=3, width=50, font=("Arial", 12))
UserPrompt.pack(padx=20, pady=10)
SendButton = ttk.Button(root, text="➤", command=lambda: Generate(UserPrompt))
SendButton.pack(padx=20, pady=10)
HostLabel=ttk.Label(root, text="Host for Ollama", font=('Arial', 11))
HostLabel.pack(padx=20, pady=10)
HostServer = ttk.Entry()
HostServer.pack(padx=20, pady=10)
HostButton=ttk.Button(root, text="Set", command=lambda: SetServer(HostServer.get()))
HostButton.pack(padx=20, pady=10)
LLMsel=ttk.Combobox(root, state="readonly")
LLMsel.pack()
LLMsel.bind("<<ComboboxSelected>>", lambda event: SetLLM())
root.mainloop()
exitwindow = tk.Tk()
