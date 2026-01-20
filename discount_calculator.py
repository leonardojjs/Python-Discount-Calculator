import tkinter as tk
from tkinter import messagebox


def calculate_total():
    try:
        price = float(entry_price.get())
        discount = float(entry_discount.get())

        if price < 0 or discount < 0:
            raise ValueError

        discount_amount = price * (discount / 100)
        final_price = price - discount_amount

        # Format to Indonesian Rupiah
        formatted_price = f"Rp. {final_price:,.0f}.00".replace(",", ".")

        result_label.config(
            text=f"Final Price: {formatted_price}"
        )

    except ValueError:
        messagebox.showerror(
            "Input Error",
            "Please enter valid non-negative numbers"
        )


# Main window
root = tk.Tk()
root.title("Discount Calculator")
root.geometry("350x260")
root.resizable(False, False)

# Labels and Entry fields
tk.Label(root, text="Original Price", font=("Arial", 12)).pack(pady=5)
entry_price = tk.Entry(root, font=("Arial", 12))
entry_price.pack()

tk.Label(root, text="Discount (%)", font=("Arial", 12)).pack(pady=5)
entry_discount = tk.Entry(root, font=("Arial", 12))
entry_discount.pack()

# Calculate button
tk.Button(
    root,
    text="Calculate",
    font=("Arial", 12),
    command=calculate_total
).pack(pady=10)

# Result display
result_label = tk.Label(
    root,
    text="Final Price: Rp. -",
    font=("Arial", 12, "bold")
)
result_label.pack(pady=15)

root.mainloop()
