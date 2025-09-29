import tkinter as tk
from tkinter import ttk

def create_feedback_form():
    # 1. Initialize the main window
    window = tk.Tk()
    window.title("Customer Feedback Form")
    window.geometry("450x500") # Increased height slightly for the new title
    window.resizable(False, False)

    # Configure the main grid layout for centering
    window.columnconfigure(0, weight=1)
    window.rowconfigure(0, weight=1)
    
    # --- Data Variables (using Tkinter StringVars for Entry widgets) ---
    name_var = tk.StringVar()
    email_var = tk.StringVar()
    # Note: The multi-line Text widget does not use a StringVar.

    # --- 2. Main Frame for Layout ---
    # We use a frame to hold all elements with uniform padding
    form_frame = ttk.Frame(window, padding="25")
    form_frame.grid(row=0, column=0, sticky="nsew")

    # Set up grid column stretching within the frame (Column 1 gets the space)
    form_frame.columnconfigure(1, weight=1)

    # --- 3. Submission Function ---
    def submit_feedback():
        # Retrieve data from Entry widgets using .get() on the StringVar
        name = name_var.get()
        email = email_var.get()

        # Retrieve data from the Text widget using .get('1.0', 'end-1c')
        # '1.0' is the start (line 1, character 0)
        # 'end-1c' is the end (excluding the trailing newline character)
        feedback = feedback_text_box.get('1.0', 'end-1c')

        # Print the collected data to the console
        print("-" * 30)
        print("FEEDBACK SUBMITTED:")
        print(f"Name: {name}")
        print(f"Email: {email}")
        print(f"Feedback:")
        print(f"---")
        print(feedback)
        print("-" * 30)

        # Functionality to clear the fields after submission
        name_var.set("")
        email_var.set("")
        # To clear the Text widget: delete from start ('1.0') to end ('end')
        feedback_text_box.delete('1.0', 'end')
        
        # Update the status label
        status_label.config(text="Feedback submitted! Check console.")


    # --- 4. Widgets: Title ---
    title_label = ttk.Label(
        form_frame, 
        text="Please provide feedback on your experience", 
        font=("Arial", 16, "bold")
    )
    # Place title across both columns at the top (row 0)
    title_label.grid(row=0, column=0, columnspan=2, pady=(0, 25), sticky="ew")


    # --- 5. Widgets: Name Input (Entry) ---
    row_counter = 1 # Start inputs at row 1 (since row 0 is the title)

    # Name Label
    ttk.Label(form_frame, text="Name:").grid(row=row_counter, column=0, sticky="w", pady=5, padx=5)
    # Name Entry Box
    ttk.Entry(form_frame, textvariable=name_var, width=50).grid(row=row_counter, column=1, sticky="ew", pady=5, padx=5)

    row_counter += 1

    # --- 6. Widgets: Email Input (Entry) ---

    # Email Label
    ttk.Label(form_frame, text="Email:").grid(row=row_counter, column=0, sticky="w", pady=5, padx=5)
    # Email Entry Box
    ttk.Entry(form_frame, textvariable=email_var, width=50).grid(row=row_counter, column=1, sticky="ew", pady=5, padx=5)

    row_counter += 1

    # --- 7. Widgets: Feedback Input (Text Box) ---

    # Feedback Label
    ttk.Label(form_frame, text="Feedback:").grid(row=row_counter, column=0, sticky="nw", pady=15, padx=5)
    
    # Multi-line Text Box
    feedback_text_box = tk.Text(
        form_frame,
        height=10,  # Height in lines
        width=40,   # Width in characters
        wrap="word",
        borderwidth=1,
        relief="sunken"
    )
    feedback_text_box.grid(row=row_counter, column=1, sticky="ew", pady=15, padx=5)

    row_counter += 1
    
    # --- 8. Submit Button ---
    submit_button = ttk.Button(
        form_frame,
        text="Submit Feedback",
        command=submit_feedback
    )
    # Place button below the text box, spanning both columns
    submit_button.grid(row=row_counter, column=0, columnspan=2, pady=20, sticky="ew")

    row_counter += 1
    
    # --- 9. Status Label for User Confirmation ---
    status_label = ttk.Label(form_frame, text="", foreground="green")
    status_label.grid(row=row_counter, column=0, columnspan=2, pady=5)


    # 10. Start the main loop
    window.mainloop()

if __name__ == "__main__":
    create_feedback_form()