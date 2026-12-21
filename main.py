
import tkinter as tk
from ollama import Client
def Generate(inputbox):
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
client = None

def SetServer(serverURL):
    global client

    if not serverURL.startswith(("http://", "https://")):
        serverURL = "http://" + serverURL

    try:
        client = Client(host=serverURL)

        models = client.list()

        
        LLMlist.delete("1.0", tk.END)

       
        for model in models["models"]:
            LLMlist.insert(tk.END, model["model"] + "\n")

        print("Connected!")

    except Exception as e:
        LLMlist.delete("1.0", tk.END)
        LLMlist.insert(tk.END, f"Connection failed:\n{e}")
llm = None

def SetLLM():
    global llm
    llm = LLMsel.get()


root=tk.Tk()
root.geometry("500x500")
root.title("Ollama Local LLM Access")
LLMresponse=tk.Text(root, height=12, width=50, font=("Arial", 12))
LLMresponse.pack(padx=20)
UserPrompt = tk.Text(root, height=3, width=50, font=("Arial", 12))
UserPrompt.pack(padx=20, pady=10)
SendButton = tk.Button(root, text="➤", command=lambda: Generate(UserPrompt))
SendButton.pack(padx=20, pady=10)
HostLabel=tk.Label(root, text="Host for Ollama", font=('Arial', 11))
HostLabel.pack(padx=20, pady=10)
HostServer = tk.Entry()
HostServer.pack(padx=20, pady=10)
HostButton=tk.Button(root, text="Set", command=lambda: SetServer(HostServer.get()))
HostButton.pack(padx=20, pady=10)
LLMWindow = tk.Toplevel(root)
LLMWindow.geometry("400x500")
LLMWindow.title("LLMs Available")
LLMlist=tk.Text(LLMWindow)
LLMlist.pack()
LLMsel=tk.Entry(root)
LLMsel.pack()
LLMButton=tk.Button(root, text="Set", command=lambda: SetLLM())
LLMButton.pack()
