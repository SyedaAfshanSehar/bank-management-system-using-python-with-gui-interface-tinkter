import tkinter as tk
from tkinter import messagebox
import random
from datetime import datetime

class BankApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Smart Bank Management System")
        self.root.geometry("900x550")
        self.root.config(bg="#e8f0fe")

        self.accounts = {}
        self.current_account = None

        self.create_login_ui()

    # ---------------- LOGIN UI ----------------
    def create_login_ui(self):
        self.clear_window()

        tk.Label(self.root, text="SMART BANK SYSTEM",
                 font=("Segoe UI", 22, "bold"),
                 bg="#e8f0fe", fg="#1a237e").pack(pady=30)

        frame = tk.Frame(self.root, bg="white", padx=30, pady=30)
        frame.pack()

        tk.Label(frame, text="Account Number",
                 font=("Segoe UI", 12),
                 bg="white").grid(row=0, column=0, pady=10)

        self.acc_entry = tk.Entry(frame, width=25)
        self.acc_entry.grid(row=0, column=1)

        tk.Label(frame, text="Account Holder Name",
                 font=("Segoe UI", 12),
                 bg="white").grid(row=1, column=0, pady=10)

        self.name_entry = tk.Entry(frame, width=25)
        self.name_entry.grid(row=1, column=1)

        tk.Button(frame, text="Login",
                  width=20, bg="#1a237e", fg="white",
                  command=self.login).grid(row=2, columnspan=2, pady=15)

        tk.Button(frame, text="Create New Account",
                  width=20, bg="#388e3c", fg="white",
                  command=self.create_account).grid(row=3, columnspan=2)

    # ---------------- CREATE ACCOUNT ----------------
    def create_account(self):
        name = self.name_entry.get()
        if name == "":
            messagebox.showerror("Error", "Enter Name")
            return

        acc_no = random.randint(100000, 999999)
        self.accounts[acc_no] = {
            "name": name,
            "balance": 0,
            "transactions": []
        }

        messagebox.showinfo("Account Created",
                            f"Account Number: {acc_no}\nName: {name}")

    # ---------------- LOGIN ----------------
    def login(self):
        try:
            acc = int(self.acc_entry.get())
            name = self.name_entry.get()

            if acc in self.accounts and self.accounts[acc]["name"] == name:
                self.current_account = acc
                self.dashboard()
            else:
                messagebox.showerror("Error", "Invalid Login Details")
        except:
            messagebox.showerror("Error", "Enter valid Account Number")

    # ---------------- DASHBOARD ----------------
    def dashboard(self):
        self.clear_window()

        top = tk.Frame(self.root, bg="#1a237e", height=80)
        top.pack(fill="x")

        tk.Label(top, text=f"Welcome, {self.accounts[self.current_account]['name']}",
                 font=("Segoe UI", 16, "bold"),
                 bg="#1a237e", fg="white").pack(pady=20)

        left = tk.Frame(self.root, width=250, bg="#283593")
        left.pack(side="left", fill="y")

        btn_style = {"width": 20, "bg": "#3949ab", "fg": "white", "font": ("Segoe UI", 11)}

        tk.Button(left, text="Deposit", command=self.deposit_ui, **btn_style).pack(pady=10)
        tk.Button(left, text="Withdraw", command=self.withdraw_ui, **btn_style).pack(pady=10)
        tk.Button(left, text="Transfer", command=self.transfer_ui, **btn_style).pack(pady=10)
        tk.Button(left, text="Transactions", command=self.transactions_ui, **btn_style).pack(pady=10)
        tk.Button(left, text="Logout", command=self.create_login_ui,
                  bg="#c62828", fg="white", width=20).pack(pady=30)

        self.main_area = tk.Frame(self.root, bg="#e8f0fe")
        self.main_area.pack(fill="both", expand=True)

        self.show_balance()

    # ---------------- BALANCE ----------------
    def show_balance(self):
        self.clear_main()

        bal = self.accounts[self.current_account]["balance"]
        tk.Label(self.main_area, text="Current Balance",
                 font=("Segoe UI", 18),
                 bg="#e8f0fe").pack(pady=30)

        tk.Label(self.main_area, text=f"Rs. {bal}",
                 font=("Segoe UI", 30, "bold"),
                 fg="#2e7d32", bg="#e8f0fe").pack()

    # ---------------- DEPOSIT ----------------
    def deposit_ui(self):
        self.amount_ui("Deposit Amount", self.deposit)

    def deposit(self, amount):
        self.accounts[self.current_account]["balance"] += amount
        self.log_transaction(f"Deposited Rs. {amount}")
        self.show_balance()

    # ---------------- WITHDRAW ----------------
    def withdraw_ui(self):
        self.amount_ui("Withdraw Amount", self.withdraw)

    def withdraw(self, amount):
        if amount > self.accounts[self.current_account]["balance"]:
            messagebox.showerror("Error", "Insufficient Balance")
        else:
            self.accounts[self.current_account]["balance"] -= amount
            self.log_transaction(f"Withdrawn Rs. {amount}")
            self.show_balance()

    # ---------------- AMOUNT INPUT ----------------
    def amount_ui(self, title, action):
        self.clear_main()

        tk.Label(self.main_area, text=title,
                 font=("Segoe UI", 16),
                 bg="#e8f0fe").pack(pady=20)

        entry = tk.Entry(self.main_area, width=30)
        entry.pack(pady=10)

        def submit():
            try:
                amount = float(entry.get())
                if amount <= 0:
                    raise ValueError
                action(amount)
            except:
                messagebox.showerror("Error", "Enter valid amount")

        tk.Button(self.main_area, text="Submit",
                  bg="#1a237e", fg="white",
                  width=20, command=submit).pack(pady=10)

    # ---------------- TRANSFER ----------------
    def transfer_ui(self):
        self.clear_main()

        tk.Label(self.main_area, text="Transfer Money",
                 font=("Segoe UI", 16),
                 bg="#e8f0fe").pack(pady=15)

        to_entry = tk.Entry(self.main_area, width=30)
        to_entry.insert(0, "Receiver Account No")
        to_entry.pack(pady=5)

        amt_entry = tk.Entry(self.main_area, width=30)
        amt_entry.insert(0, "Amount")
        amt_entry.pack(pady=5)

        def transfer():
            try:
                to_acc = int(to_entry.get())
                amt = float(amt_entry.get())

                if to_acc not in self.accounts:
                    messagebox.showerror("Error", "Account not found")
                elif amt > self.accounts[self.current_account]["balance"]:
                    messagebox.showerror("Error", "Insufficient Balance")
                else:
                    self.accounts[self.current_account]["balance"] -= amt
                    self.accounts[to_acc]["balance"] += amt
                    self.log_transaction(f"Transferred Rs. {amt} to {to_acc}")
                    messagebox.showinfo("Success", "Transfer Successful")
                    self.show_balance()
            except:
                messagebox.showerror("Error", "Invalid Input")

        tk.Button(self.main_area, text="Transfer",
                  bg="#388e3c", fg="white",
                  width=20, command=transfer).pack(pady=15)

    # ---------------- TRANSACTIONS ----------------
    def transactions_ui(self):
        self.clear_main()

        tk.Label(self.main_area, text="Transaction History",
                 font=("Segoe UI", 16),
                 bg="#e8f0fe").pack(pady=10)

        box = tk.Listbox(self.main_area, width=80, height=15)
        box.pack()

        for t in self.accounts[self.current_account]["transactions"]:
            box.insert(tk.END, t)

    # ---------------- UTILITIES ----------------
    def log_transaction(self, text):
        time = datetime.now().strftime("%d-%m-%Y %H:%M")
        self.accounts[self.current_account]["transactions"].append(f"{time} - {text}")

    def clear_window(self):
        for w in self.root.winfo_children():
            w.destroy()

    def clear_main(self):
        for w in self.main_area.winfo_children():
            w.destroy()


# ---------------- RUN APP ----------------
root = tk.Tk()
app = BankApp(root)
root.mainloop()
