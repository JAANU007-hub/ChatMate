import tkinter as tk
from tkinter import ttk
from datetime import datetime
from chatbot import get_response
from chat_history import save_message, load_history
import tkinter.font as tkfont

# ==================================================
# 1. COLOUR THEME
# ==================================================

BG = "#F5F0FF"
SIDEBAR = "#30205A"
PRIMARY = "#7952CC"
LIGHT_PURPLE = "#E6D9FF"
WHITE = "#FFFFFF"
TEXT = "#25213A"
GREY = "#858094"
GREEN = "#43B581"

THEMES = {
    "Lavender Dream": {
        "BG": "#F5F0FF",
        "SIDEBAR": "#30205A",
        "PRIMARY": "#7952CC",
        "LIGHT_PURPLE": "#E6D9FF",
        "WHITE": "#FFFFFF",
        "TEXT": "#25213A",
        "GREY": "#858094",
        "GREEN": "#43B581"
    },

    "Pink Blossom": {
        "BG": "#FFF0F5",
        "SIDEBAR": "#713B58",
        "PRIMARY": "#D66A9A",
        "LIGHT_PURPLE": "#FAD5E5",
        "WHITE": "#FFFFFF",
        "TEXT": "#402638",
        "GREY": "#987F8D",
        "GREEN": "#43A982"
    },

    "Ocean Blue": {
        "BG": "#EDF6FF",
        "SIDEBAR": "#203D62",
        "PRIMARY": "#438ACB",
        "LIGHT_PURPLE": "#D5E9FF",
        "WHITE": "#FFFFFF",
        "TEXT": "#1D3047",
        "GREY": "#77899C",
        "GREEN": "#43A982"
    }
}

# ==================================================
# 2. MAIN WINDOW
# ==================================================

root = tk.Tk()

root.title("ChatMate | Rule-Based Chatbot")
root.geometry("1250x780")
root.minsize(1000, 650)
root.configure(bg=BG)



def apply_theme(theme_name):

    global BG, SIDEBAR, PRIMARY
    global LIGHT_PURPLE, WHITE, TEXT, GREY, GREEN

    theme = THEMES[theme_name]

    # Store old colours
    old_colors = {
        "BG": BG,
        "SIDEBAR": SIDEBAR,
        "PRIMARY": PRIMARY,
        "LIGHT_PURPLE": LIGHT_PURPLE,
        "WHITE": WHITE,
        "TEXT": TEXT,
        "GREY": GREY,
        "GREEN": GREEN
    }

    # Update colour variables
    BG = theme["BG"]
    SIDEBAR = theme["SIDEBAR"]
    PRIMARY = theme["PRIMARY"]
    LIGHT_PURPLE = theme["LIGHT_PURPLE"]
    WHITE = theme["WHITE"]
    TEXT = theme["TEXT"]
    GREY = theme["GREY"]
    GREEN = theme["GREEN"]

    # Update existing widgets
    colour_map = {
        old_colors[key]: theme[key]
        for key in theme
    }

    def update_widgets(widget):

        try:
            for option in ("bg", "background", "fg", "foreground"):
                current = widget.cget(option)

                if current in colour_map:
                    widget.configure(**{
                        option: colour_map[current]
                    })

        except (tk.TclError, TypeError):
            pass

        for child in widget.winfo_children():
            update_widgets(child)

    update_widgets(root)
    root.configure(bg=BG)


def apply_font_size(size):

    font_sizes = {
        "Small": 10,
        "Medium": 12,
        "Large": 14
    }

    selected_size = font_sizes[size]

    def update_font(widget):

        try:
            current_font = widget.cget("font")

            if current_font:
                font = tkfont.Font(font=current_font)
                family = font.actual("family")
                weight = font.actual("weight")

                widget.configure(
                    font=(family, selected_size, weight)
                )

        except (tk.TclError, TypeError):
            pass

        for child in widget.winfo_children():
            update_font(child)

    update_font(root)


# ==================================================
# 3. MAIN LAYOUT
# ==================================================

main_frame = tk.Frame(root, bg=BG)
main_frame.pack(fill="both", expand=True)



def show_history():

    history_window = tk.Toplevel(root)
    history_window.title("Chat History")
    history_window.geometry("700x550")
    history_window.configure(bg="#F5F0FF")

    # Heading
    tk.Label(
        history_window,
        text="📚 Chat History",
        font=("Arial", 20, "bold"),
        bg="#F5F0FF",
        fg="#30205A"
    ).pack(pady=15)

    history = load_history()

    # Get unique dates
    dates = sorted(
        set(item["time"].split(" ")[0] for item in history),
        key=lambda d: datetime.strptime(d, "%d-%m-%Y"),
        reverse=True
    )

    # Date selector
    date_frame = tk.Frame(history_window, bg="#F5F0FF")
    date_frame.pack(fill="x", padx=20, pady=10)

    tk.Label(
        date_frame,
        text="Select Date:",
        font=("Arial", 11, "bold"),
        bg="#F5F0FF",
        fg="#30205A"
    ).pack(side="left", padx=5)

    date_var = tk.StringVar()

    date_dropdown = ttk.Combobox(
        date_frame,
        textvariable=date_var,
        values=dates,
        state="readonly",
        width=20,
        font=("Arial", 11)
    )
    date_dropdown.pack(side="left", padx=10)

    # Chat display area
    chat_display = tk.Text(
        history_window,
        font=("Arial", 11),
        bg="white",
        fg="#25213A",
        wrap="word",
        padx=15,
        pady=15,
        state="disabled"
    )
    chat_display.pack(
        fill="both",
        expand=True,
        padx=20,
        pady=10
    )

    def display_date_history(event=None):

        selected_date = date_var.get()

        chat_display.config(state="normal")
        chat_display.delete("1.0", "end")

        selected_chats = [
            item for item in history
            if item["time"].split(" ")[0] == selected_date
        ]

        for item in selected_chats:

            sender = item["sender"].capitalize()
            message = item["message"]
            time = item["time"].split(" ", 1)[1]

            chat_display.insert(
                "end",
                f"{sender}  |  {time}\n",
                "heading"
            )

            chat_display.insert(
                "end",
                f"{message}\n\n"
            )

        chat_display.config(state="disabled")

    chat_display.tag_config(
        "heading",
        foreground="#7952CC",
        font=("Arial", 10, "bold")
    )

    date_dropdown.bind(
        "<<ComboboxSelected>>",
        display_date_history
    )

    if dates:
        date_dropdown.current(0)
        display_date_history()
    else:
        chat_display.config(state="normal")
        chat_display.insert("end", "No chat history available yet.")
        chat_display.config(state="disabled")




# ==================================================
# 4. SIDEBAR
# ==================================================

sidebar = tk.Frame(
    main_frame,
    bg=SIDEBAR,
    width=225
)

sidebar.pack(side="left", fill="y")
sidebar.pack_propagate(False)


tk.Label(
    sidebar,
    text="🤖 ChatMate",
    font=("Arial", 23, "bold"),
    bg=SIDEBAR,
    fg=WHITE
).pack(pady=(30, 5))


tk.Label(
    sidebar,
    text="Your friendly chatbot",
    font=("Arial", 10),
    bg=SIDEBAR,
    fg="#C9B8EB"
).pack(pady=(0, 40))


def create_nav_button(text):

    button = tk.Button(
        sidebar,
        text=text,
        font=("Arial", 11),
        bg=SIDEBAR,
        fg=WHITE,
        activebackground=PRIMARY,
        activeforeground=WHITE,
        relief="flat",
        anchor="w",
        padx=22,
        pady=14,
        cursor="hand2"
    )

    button.pack(fill="x", padx=12, pady=3)

    return button


dashboard_btn = create_nav_button("🏠   Dashboard")
new_chat_btn = create_nav_button("💬   New Chat")
history_btn = create_nav_button("📚   Chat History")
help_btn = create_nav_button("❔   Help Centre")
settings_btn = create_nav_button("⚙️   Settings")



# Online status

status_frame = tk.Frame(sidebar, bg="#45336D")
status_frame.pack(side="bottom", fill="x", padx=15, pady=20)

tk.Label(
    status_frame,
    text="●  Online",
    font=("Arial", 11, "bold"),
    bg="#45336D",
    fg="#75E0A1",
    pady=12
).pack()


# ==================================================
# 5. MAIN CONTENT
# ==================================================

content = tk.Frame(main_frame, bg=BG)
content.pack(side="left", fill="both", expand=True)


# ==================================================
# 6. TOP HEADER
# ==================================================

header = tk.Frame(content, bg=WHITE, height=50)
header.pack(fill="x")
header.pack_propagate(False)


header_title = tk.Label(
    header,
    text="Dashboard",
    font=("Arial", 18, "bold"),
    bg=WHITE,
    fg=TEXT
)

header_title.pack(side="left", padx=25)


tk.Label(
    header,
    text="Rule-Based Chatbot  |  English",
    font=("Arial", 10),
    bg=WHITE,
    fg=GREY
).pack(side="right", padx=25)


# ==================================================
# 7. DASHBOARD BODY
# ==================================================

# Main page container
pages = tk.Frame(content, bg=BG)
pages.pack(fill="both", expand=True, padx=15, pady=10)

# Dashboard page
dashboard_page = tk.Frame(pages, bg=BG)

# New Chat page
body = tk.Frame(pages, bg=BG)

# Help Centre page
help_page = tk.Frame(pages, bg=BG)

# Settings page
settings_page = tk.Frame(pages, bg=BG)


# ==========================================
# SCROLLABLE SETTINGS PAGE
# ==========================================

settings_container = tk.Frame(settings_page, bg=BG)
settings_container.pack(fill="both", expand=True)

settings_canvas = tk.Canvas(
    settings_container,
    bg=BG,
    highlightthickness=0
)

settings_scrollbar = ttk.Scrollbar(
    settings_container,
    orient="vertical",
    command=settings_canvas.yview
)

# Inner content frame
settings_content = tk.Frame(
    settings_canvas,
    bg=BG
)

settings_content.bind(
    "<Configure>",
    lambda event: settings_canvas.configure(
        scrollregion=settings_canvas.bbox("all")
    )
)

settings_window = settings_canvas.create_window(
    (0, 0),
    window=settings_content,
    anchor="nw"
)

settings_canvas.configure(
    yscrollcommand=settings_scrollbar.set
)

settings_canvas.pack(side="left", fill="both", expand=True)
settings_scrollbar.pack(side="right", fill="y")

settings_canvas.bind(
    "<Configure>",
    lambda event: settings_canvas.itemconfig(
        settings_window,
        width=event.width
    )
)

# ==================================================
# 8. WELCOME BANNER
# ==================================================

welcome = tk.Frame(body, bg=PRIMARY, height=85)
welcome.pack(fill="x", pady=(0, 8))
welcome.pack_propagate(False)


welcome_left = tk.Frame(welcome, bg=PRIMARY)
welcome_left.pack(side="left", fill="both", expand=True, padx=25)


tk.Label(
    welcome_left,
    text="Hello! Welcome to ChatMate 👋",
    font=("Arial", 16, "bold"),
    bg=PRIMARY,
    fg=WHITE
).pack(anchor="w", pady=(12, 2))


tk.Label(
    welcome_left,
    text="Your friendly rule-based assistant is ready to chat.\n"
         "Explore topics, ask questions and enjoy the conversation!",
    font=("Arial", 9),
    bg=PRIMARY,
    fg="#F0E9FF",
    justify="left"
).pack(anchor="w")


tk.Label(
    welcome,
    text="🤖",
    font=("Arial", 35),
    bg=PRIMARY,
    fg=WHITE
).pack(side="right", padx=25)


# ==================================================
# 9. STATISTICS CARDS
# ==================================================

cards_frame = tk.Frame(body, bg=BG)
cards_frame.pack(fill="x", pady=(0, 8))


def create_card(icon, title, value, description):

    card = tk.Frame(
        cards_frame,
        bg=WHITE,
        padx=12,
        pady=6
    )

    card.pack(side="left", fill="both", expand=True, padx=6)

    tk.Label(
        card,
        text=icon,
        font=("Arial", 17),
        bg=WHITE
    ).pack(anchor="w")

    tk.Label(
        card,
        text=title,
        font=("Arial", 9, "bold"),
        bg=WHITE,
        fg=GREY
    ).pack(anchor="w", pady=(5, 0))

    tk.Label(
        card,
        text=value,
        font=("Arial", 14, "bold"),
        bg=WHITE,
        fg=PRIMARY
    ).pack(anchor="w", pady=3)

    tk.Label(
        card,
        text=description,
        font=("Arial", 9),
        bg=WHITE,
        fg=GREY
    ).pack(anchor="w")


create_card("🤖", "CHATBOT TYPE", "Rule-Based", "Keyword recognition")
create_card("📚", "SUPPORTED TOPICS", "7 Categories", "Predefined responses")
create_card("🌐", "LANGUAGE", "English", "Current language")


# ==================================================
# 10. LOWER DASHBOARD
# ==================================================

lower_frame = tk.Frame(body, bg=BG)
lower_frame.pack(fill="both", expand=True, pady=(0, 5)) 


# ==================================================
# 11. CHAT PANEL
# ==================================================

chat_panel = tk.Frame(lower_frame, bg=WHITE)

chat_panel.pack(
    side="left",
    fill="both",
    expand=True,
    padx=(0, 12)
)


# Chat header

chat_header = tk.Frame(chat_panel, bg=WHITE)
chat_header.pack(fill="x", padx=18, pady=12)


tk.Label(
    chat_header,
    text="💬 Chat with ChatMate",
    font=("Arial", 14, "bold"),
    bg=WHITE,
    fg=TEXT
).pack(side="left")


# ==================================================
# 12. CHAT SCROLL AREA
# ==================================================

chat_container = tk.Frame(chat_panel, bg="#FAF9FD")

chat_container.pack(
    fill="both",
    expand=True,
    padx=12,
    pady=(0, 10)
)


chat_canvas = tk.Canvas(
    chat_container,
    bg="#FAF9FD",
    highlightthickness=0
)

chat_scrollbar = tk.Scrollbar(
    chat_container,
    orient="vertical",
    command=chat_canvas.yview
)

messages_frame = tk.Frame(
    chat_canvas,
    bg="#FAF9FD"
)


messages_window = chat_canvas.create_window(
    (0, 0),
    window=messages_frame,
    anchor="nw"
)


def update_chat_scroll(event=None):

    chat_canvas.configure(
        scrollregion=chat_canvas.bbox("all")
    )


def resize_chat(event):

    chat_canvas.itemconfigure(
        messages_window,
        width=event.width
    )


messages_frame.bind("<Configure>", update_chat_scroll)
chat_canvas.bind("<Configure>", resize_chat)

chat_canvas.configure(
    yscrollcommand=chat_scrollbar.set
)

chat_canvas.pack(side="left", fill="both", expand=True)
chat_scrollbar.pack(side="right", fill="y")


# ==================================================
# 13. CHAT MESSAGE FUNCTION
# ==================================================

def create_rounded_bubble(parent, color, width=380, height=100, radius=18):

    canvas = tk.Canvas(
        parent,
        width=width,
        height=height,
        bg="#FAF9FD",
        highlightthickness=0
    )

    canvas.create_arc(
        0, 0, radius * 2, radius * 2,
        start=90, extent=90,
        fill=color, outline=color
    )

    canvas.create_arc(
        width - radius * 2, 0, width, radius * 2,
        start=0, extent=90,
        fill=color, outline=color
    )

    canvas.create_arc(
        0, height - radius * 2, radius * 2, height,
        start=180, extent=90,
        fill=color, outline=color
    )

    canvas.create_arc(
        width - radius * 2, height - radius * 2,
        width, height,
        start=270, extent=90,
        fill=color, outline=color
    )

    canvas.create_rectangle(
        radius, 0, width - radius, height,
        fill=color, outline=color
    )

    canvas.create_rectangle(
        0, radius, width, height - radius,
        fill=color, outline=color
    )

    return canvas


def add_message(sender, message):

    is_bot = sender == "bot"

    row = tk.Frame(messages_frame, bg="#FAF9FD")
    row.pack(fill="x", padx=10, pady=5)

    avatar = "🤖" if is_bot else "👤"
    bubble_color = WHITE if is_bot else LIGHT_PURPLE

    alignment = "w" if is_bot else "e"

    message_frame = tk.Frame(row, bg="#FAF9FD")
    message_frame.pack(anchor=alignment, padx=5)

    tk.Label(
        message_frame,
        text=avatar,
        font=("Arial", 17),
        bg="#FAF9FD"
    ).pack(side="left", padx=5)

    # Calculate bubble height based on message length
    wrap_length = 350
    estimated_lines = max(1, len(message) // 45 + 1)
    bubble_height = 65 + (estimated_lines * 17)

    # Create rounded bubble
    bubble = create_rounded_bubble(
        message_frame,
        bubble_color,
        width=380,
        height=bubble_height,
        radius=18
    )

    bubble.pack(side="left")

    # Add text on top of the rounded bubble
    bubble.create_text(
        18, 15,
        text="ChatMate" if is_bot else "You",
        anchor="nw",
        font=("Arial", 9, "bold"),
        fill=PRIMARY if is_bot else TEXT
    )

    bubble.create_text(
        18, 38,
        text=message,
        anchor="nw",
        width=wrap_length,
        font=("Arial", 10),
        fill=TEXT
    )

    bubble.create_text(
        360, bubble_height - 18,
        text=datetime.now().strftime("%I:%M %p"),
        anchor="ne",
        font=("Arial", 8),
        fill=GREY
    )

    root.after_idle(lambda: chat_canvas.yview_moveto(1.0))


# ==================================================
# 14. CLEAR CHAT FUNCTION
# ==================================================

def clear_chat():

    # Remove all previous messages
    for widget in messages_frame.winfo_children():
        widget.destroy()

    # Show a fresh welcome message
    add_message(
        "bot",
        "Hello! Welcome back to ChatMate. "
        "How can I help you today?"
    )

    # Reset scrolling position
    root.update_idletasks()
    chat_canvas.yview_moveto(0)


clear_btn = tk.Button(
    chat_header,
    text="🗑 Clear Chat",
    font=("Arial", 9),
    bg="#F5F0FF",
    fg=PRIMARY,
    relief="flat",
    command=clear_chat,
    cursor="hand2"
)

clear_btn.pack(side="right")


# Initial bot message

add_message(
    "bot",
    "Hello! Welcome to ChatMate. I'm your rule-based assistant. "
    "Ask me something from my supported topics!"
)


# ==================================================
# 15. MESSAGE INPUT
# ==================================================

input_frame = tk.Frame(chat_panel, bg=WHITE)

input_frame.pack(
    side="bottom",
    fill="x",
    padx=12,
    pady=12,
    before=chat_container
)

entry = tk.Entry(
    input_frame,
    font=("Arial", 11),
    bg="#F5F0FF",
    fg=TEXT,
    relief="flat"
)

entry.pack(
    side="left",
    fill="x",
    expand=True,
    ipady=12,
    padx=(0, 10)
)


def send_message(event=None):

    message = entry.get().strip()

    if not message:
        return "break"

    # Display user message
    add_message("user", message)
    save_message("user", message)

    # Get response from chatbot.py
    try:
        response = get_response(message)

        # Display and save bot response
        def send_bot_response():
            add_message("bot", response)
            save_message("bot", response)

        root.after(400, send_bot_response)

    except Exception as e:
        import traceback

        print("\n========== CHATBOT ERROR ==========")
        traceback.print_exc()
        print("===================================\n")

        add_message("bot", f"Sorry! Something went wrong: {e}")

    entry.delete(0, tk.END)

    return "break"


send_btn = tk.Button(
    input_frame,
    text="Send ➤",
    font=("Arial", 10, "bold"),
    bg=PRIMARY,
    fg=WHITE,
    activebackground=SIDEBAR,
    activeforeground=WHITE,
    relief="flat",
    padx=20,
    pady=10,
    command=send_message,
    cursor="hand2"
)

send_btn.pack(side="right")

entry.bind("<Return>", send_message)




# ==================================================
# 16. RIGHT TOPICS PANEL
# ==================================================

help_panel = tk.Frame(
    lower_frame,
    bg=WHITE,
    width=245
)

help_panel.pack(side="right", fill="y")
help_panel.pack_propagate(False)


tk.Label(
    help_panel,
    text="✨ Explore Topics",
    font=("Arial", 14, "bold"),
    bg=WHITE,
    fg=TEXT
).pack(anchor="w", padx=15, pady=(15, 5))


tk.Label(
    help_panel,
    text="Here are some things you can ask me:",
    font=("Arial", 9),
    bg=WHITE,
    fg=GREY
).pack(anchor="w", padx=15, pady=(0, 10))


# ==================================================
# 17. SCROLLABLE TOPICS
# ==================================================

topics_container = tk.Frame(help_panel, bg=WHITE)
topics_container.pack(fill="both", expand=True)


topics_canvas = tk.Canvas(
    topics_container,
    bg=WHITE,
    highlightthickness=0
)

topics_scroll = tk.Scrollbar(
    topics_container,
    orient="vertical",
    command=topics_canvas.yview
)

topics_frame = tk.Frame(
    topics_canvas,
    bg=WHITE
)


topics_window = topics_canvas.create_window(
    (0, 0),
    window=topics_frame,
    anchor="nw"
)


def update_topics(event=None):

    topics_canvas.configure(
        scrollregion=topics_canvas.bbox("all")
    )


def resize_topics(event):

    topics_canvas.itemconfigure(
        topics_window,
        width=event.width
    )


topics_frame.bind("<Configure>", update_topics)
topics_canvas.bind("<Configure>", resize_topics)

topics_canvas.configure(
    yscrollcommand=topics_scroll.set
)

topics_canvas.pack(side="left", fill="both", expand=True)
topics_scroll.pack(side="right", fill="y")


# ==================================================
# 18. TOPIC SUGGESTIONS
# ==================================================

# ==================================================
# EXPLORE TOPICS
# ==================================================

general_topics = [
    ("👋", "Greetings", "Hello, Hi, Hey", "Hello"),
    ("😊", "Personal", "How are you?", "How are you?"),
    ("🤖", "About Bot", "What is your name?", "What is your name?"),
    ("🆘", "Assistance", "Can you help me?", "Help"),
    ("🕒", "Time", "What is the time?", "What is the time?"),
    ("🙏", "Appreciation", "Thank you", "Thank you"),
    ("👋", "Goodbye", "Bye, See you", "Bye")
]

it_topics = [
    ("🐍", "Python", "What is Python?", "What is Python?"),
    ("🌐", "HTML", "What is HTML?", "What is HTML?"),
    ("🎨", "CSS", "What is CSS?", "What is CSS?"),
    ("💻", "JavaScript", "What is JavaScript?", "What is JavaScript?"),
    ("🤖", "Rule-Based Chatbot", "What is a rule-based chatbot?", "What is a rule based chatbot?"),
    ("🖥️", "Computer", "What is a computer?", "What is a computer?"),
    ("💻", "C Programming", "What is C programming?", "What is C programming?"),
    ("☕", "Java", "What is Java?", "What is Java?"),
    ("🗄️", "DBMS", "What is DBMS?", "What is DBMS?"),
    ("📊", "SQL", "What is SQL?", "What is SQL?")
]


def select_topic(example):
    entry.delete(0, tk.END)
    entry.insert(0, example)
    entry.focus_set()


def display_topics(category, topics):

    heading = tk.Label(
        topics_frame,
        text=category,
        font=("Arial", 11, "bold"),
        bg=WHITE,
        fg=SIDEBAR,
        anchor="w"
    )
    heading.pack(fill="x", padx=12, pady=(12, 5))

    for icon, title, description, example in topics:

        card = tk.Button(
            topics_frame,
            text=f"{icon}  {title}\n{description}",
            font=("Arial", 10),
            bg="#F5F0FF",
            fg=PRIMARY,
            activebackground=LIGHT_PURPLE,
            activeforeground=SIDEBAR,
            relief="flat",
            bd=0,
            anchor="w",
            justify="left",
            padx=12,
            pady=12,
            cursor="hand2",
            command=lambda msg=example: select_topic(msg)
        )

        card.pack(fill="x", padx=12, pady=5)


display_topics("💬 GENERAL CONVERSATION", general_topics)
display_topics("💻 IT KNOWLEDGE", it_topics)



# ==================================================
# CHATMATE ANIMATED ROBOT
# ==================================================

def animate_robot(canvas, frame=0):

    canvas.delete("all")

    # Gentle bouncing movement
    import math
    bounce = math.sin(frame * 0.15) * 4

    # Robot position
    y = bounce

    # Antenna
    canvas.create_line(
        85, 28 + y,
        85, 15 + y,
        fill="#FFFFFF",
        width=3
    )

    # Antenna light
    canvas.create_oval(
        79, 5 + y,
        91, 17 + y,
        fill="#F5C9E7",
        outline="#FFFFFF",
        width=2
    )

    # Ears
    canvas.create_oval(
        32, 48 + y,
        48, 72 + y,
        fill="#C9B4F5",
        outline="#FFFFFF",
        width=2
    )

    canvas.create_oval(
        122, 48 + y,
        138, 72 + y,
        fill="#C9B4F5",
        outline="#FFFFFF",
        width=2
    )

    # Robot head
    canvas.create_oval(
        42, 25 + y,
        128, 105 + y,
        fill="#FFFFFF",
        outline="#C9B4F5",
        width=3
    )

    # Eyes - blink occasionally
    if frame % 35 in (0, 1, 2):

        canvas.create_line(
            65, 62 + y,
            76, 62 + y,
            fill="#7952CC",
            width=3
        )

        canvas.create_line(
            94, 62 + y,
            105, 62 + y,
            fill="#7952CC",
            width=3
        )

    else:

        canvas.create_oval(
            66, 55 + y,
            76, 69 + y,
            fill="#7952CC",
            outline=""
        )

        canvas.create_oval(
            95, 55 + y,
            105, 69 + y,
            fill="#7952CC",
            outline=""
        )

    # Smile
    canvas.create_arc(
        73, 65 + y,
        98, 88 + y,
        start=200,
        extent=140,
        style="arc",
        outline="#7952CC",
        width=2
    )

    # Body
    canvas.create_rectangle(
        55, 103 + y,
        115, 148 + y,
        fill="#E6D9FF",
        outline="#FFFFFF",
        width=3
    )

    # Body decoration
    canvas.create_oval(
        77, 115 + y,
        93, 131 + y,
        fill="#7952CC",
        outline=""
    )

    # Left arm
    canvas.create_line(
        55, 112 + y,
        35, 125 + y,
        fill="#FFFFFF",
        width=6,
        capstyle="round"
    )

    canvas.create_oval(
        28, 119 + y,
        40, 131 + y,
        fill="#F5C9E7",
        outline="#FFFFFF"
    )

    # Waving right arm
    wave = math.sin(frame * 0.22) * 12

    canvas.create_line(
        115, 112 + y,
        133, 90 + y + wave,
        fill="#FFFFFF",
        width=6,
        capstyle="round"
    )

    canvas.create_oval(
        127, 82 + y + wave,
        141, 96 + y + wave,
        fill="#F5C9E7",
        outline="#FFFFFF"
    )

    # Feet
    canvas.create_oval(
        58, 138 + y,
        78, 148 + y,
        fill="#7952CC",
        outline=""
    )

    canvas.create_oval(
        93, 138 + y,
        113, 148 + y,
        fill="#7952CC",
        outline=""
    )

    # Repeat animation
    canvas.after(
        100,
        lambda: animate_robot(canvas, frame + 1)
    )




# ==================================================
# NEW DASHBOARD PAGE
# ==================================================

# Welcome Banner
welcome_banner = tk.Frame(
    dashboard_page,
    bg=PRIMARY,
    height=120
)

welcome_banner.pack(fill="x", pady=(0, 15))
welcome_banner.pack_propagate(False)

tk.Label(
    welcome_banner,
    text="Welcome to ChatMate! 👋",
    font=("Arial", 20, "bold"),
    bg=PRIMARY,
    fg=WHITE
).pack(anchor="w", padx=25, pady=(20, 5))

tk.Label(
    welcome_banner,
    text="Your friendly rule-based chatbot is ready to assist you.",
    font=("Arial", 11),
    bg=PRIMARY,
    fg="#F0E9FF"
).pack(anchor="w", padx=25)


# Animated Robot Mascot
# Animated Robot Mascot
robot_canvas = tk.Canvas(
    welcome_banner,
    width=170,
    height=150,
    bg=PRIMARY,
    highlightthickness=0
)

robot_canvas.place(
    relx=0.98,
    rely=0.5,
    anchor="e"
)

animate_robot(robot_canvas)

# ==================================================
# DASHBOARD STATISTICS
# ==================================================

history_data = load_history()

total_messages = len(history_data)

user_messages = sum(
    1 for item in history_data
    if item["sender"] == "user"
)

bot_responses = sum(
    1 for item in history_data
    if item["sender"] == "bot"
)

chat_dates = set(
    item["time"].split(" ")[0]
    for item in history_data
)

total_sessions = len(chat_dates)


stats_frame = tk.Frame(dashboard_page, bg=BG)
stats_frame.pack(fill="x", pady=10)


def dashboard_card(parent, icon, title, value, description):

    card = tk.Frame(
        parent,
        bg=WHITE,
        padx=15,
        pady=15
    )

    card.pack(
        side="left",
        fill="both",
        expand=True,
        padx=6
    )

    tk.Label(
        card,
        text=icon,
        font=("Arial", 22),
        bg=WHITE
    ).pack(anchor="w")

    tk.Label(
        card,
        text=title,
        font=("Arial", 9, "bold"),
        bg=WHITE,
        fg=GREY
    ).pack(anchor="w", pady=(8, 2))

    tk.Label(
        card,
        text=str(value),
        font=("Arial", 19, "bold"),
        bg=WHITE,
        fg=PRIMARY
    ).pack(anchor="w")

    tk.Label(
        card,
        text=description,
        font=("Arial", 9),
        bg=WHITE,
        fg=GREY
    ).pack(anchor="w", pady=(3, 0))


dashboard_card(
    stats_frame,
    "💬",
    "TOTAL MESSAGES",
    total_messages,
    "Messages exchanged"
)

dashboard_card(
    stats_frame,
    "👤",
    "USER MESSAGES",
    user_messages,
    "Messages sent"
)

dashboard_card(
    stats_frame,
    "🤖",
    "BOT RESPONSES",
    bot_responses,
    "Responses generated"
)

dashboard_card(
    stats_frame,
    "📅",
    "ACTIVE DAYS",
    total_sessions,
    "Days with conversations"
)



# ==================================================
# HELP CENTRE PAGE
# ==================================================

help_page = tk.Frame(pages, bg=BG)

# Welcome banner
help_banner = tk.Frame(
    help_page,
    bg=PRIMARY,
    height=115
)

help_banner.pack(fill="x", pady=(0, 15))
help_banner.pack_propagate(False)

tk.Label(
    help_banner,
    text="How can we help you? 💜",
    font=("Arial", 20, "bold"),
    bg=PRIMARY,
    fg=WHITE
).pack(anchor="w", padx=25, pady=(20, 5))

tk.Label(
    help_banner,
    text="Find answers and learn how to use ChatMate.",
    font=("Arial", 11),
    bg=PRIMARY,
    fg="#F0E9FF"
).pack(anchor="w", padx=25)


# Scrollable Help Centre

help_container = tk.Frame(help_page, bg=BG)
help_container.pack(fill="both", expand=True)

help_canvas = tk.Canvas(
    help_container,
    bg=BG,
    highlightthickness=0
)

help_scrollbar = ttk.Scrollbar(
    help_container,
    orient="vertical",
    command=help_canvas.yview
)

help_content = tk.Frame(
    help_canvas,
    bg=BG
)

help_content.bind(
    "<Configure>",
    lambda event: help_canvas.configure(
        scrollregion=help_canvas.bbox("all")
    )
)

help_window = help_canvas.create_window(
    (0, 0),
    window=help_content,
    anchor="nw"
)

help_canvas.configure(
    yscrollcommand=help_scrollbar.set
)

help_canvas.pack(
    side="left",
    fill="both",
    expand=True
)

help_scrollbar.pack(
    side="right",
    fill="y"
)

# Keep content width equal to Canvas width
help_canvas.bind(
    "<Configure>",
    lambda event: help_canvas.itemconfig(
        help_window,
        width=event.width
    )
)


def help_mousewheel(event):

    help_canvas.yview_scroll(
        int(-1 * (event.delta / 120)),
        "units"
    )


help_canvas.bind(
    "<MouseWheel>",
    help_mousewheel
)


def create_help_card(parent, icon, title, description):

    card = tk.Frame(
        parent,
        bg=WHITE,
        padx=18,
        pady=14
    )

    card.pack(fill="x", pady=6)

    tk.Label(
        card,
        text=f"{icon}  {title}",
        font=("Arial", 12, "bold"),
        bg=WHITE,
        fg=PRIMARY
    ).pack(anchor="w")

    tk.Label(
        card,
        text=description,
        font=("Arial", 10),
        bg=WHITE,
        fg=TEXT,
        justify="left",
        wraplength=850
    ).pack(anchor="w", pady=(7, 0))

    return card


# Getting Started
create_help_card(
    help_content,
    "🚀",
    "Getting Started",
    "1. Open New Chat from the sidebar.\n"
    "2. Type your question in the message box.\n"
    "3. Click Send or press Enter.\n"
    "4. ChatMate will generate a response based on its predefined rules."
)


# Supported Topics
create_help_card(
    help_content,
    "💻",
    "Supported Topics",
    "ChatMate supports general conversations and IT-related questions, "
    "including Python, HTML, CSS, JavaScript, C Programming, Java, DBMS and SQL."
)


# Chat History
create_help_card(
    help_content,
    "📚",
    "Chat History",
    "Visit Chat History from the sidebar to view your previous conversations. "
    "Select a date to find messages from that particular day."
)


# Frequently Asked Questions
create_help_card(
    help_content,
    "❓",
    "Frequently Asked Questions",
    "Q: Is ChatMate an AI-powered chatbot?\n"
    "A: No. ChatMate is a rule-based chatbot that uses predefined responses.\n\n"
    "Q: Why doesn't ChatMate understand my question?\n"
    "A: Try using simple words or asking a question from its supported topics.\n\n"
    "Q: Can I view previous conversations?\n"
    "A: Yes! Open the Chat History section."
)


# Troubleshooting
create_help_card(
    help_content,
    "🛠️",
    "Troubleshooting",
    "If ChatMate does not respond, check that your message is not empty. "
    "If the application displays an error, check the PowerShell terminal "
    "for details and restart the application if necessary."
)


# About ChatMate
create_help_card(
    help_content,
    "🤖",
    "About ChatMate",
    "ChatMate is a Python-based desktop chatbot developed using Tkinter. "
    "It follows a rule-based approach using keywords, conditions and "
    "predefined responses."
)




# ==================================================
# QUICK ACTIONS
# ==================================================

quick_frame = tk.Frame(
    dashboard_page,
    bg=WHITE,
    padx=20,
    pady=15
)

quick_frame.pack(fill="x", pady=15)

tk.Label(
    quick_frame,
    text="⚡ Quick Actions",
    font=("Arial", 14, "bold"),
    bg=WHITE,
    fg=TEXT
).pack(anchor="w", pady=(0, 12))


def quick_button(text, command):

    tk.Button(
        quick_frame,
        text=text,
        font=("Arial", 10, "bold"),
        bg="#F5F0FF",
        fg=PRIMARY,
        activebackground=LIGHT_PURPLE,
        relief="flat",
        cursor="hand2",
        padx=15,
        pady=12,
        command=command
    ).pack(side="left", padx=(0, 12))


quick_button("💬 Start New Chat", lambda: start_new_chat())
quick_button("📚 Chat History", show_history)


# ==================================================
# RECENT ACTIVITY
# ==================================================

activity_frame = tk.Frame(
    dashboard_page,
    bg=WHITE,
    padx=20,
    pady=15
)

activity_frame.pack(fill="both", expand=True, pady=(0, 10))

tk.Label(
    activity_frame,
    text="🕒 Recent Activity",
    font=("Arial", 14, "bold"),
    bg=WHITE,
    fg=TEXT
).pack(anchor="w", pady=(0, 10))


if history_data:

    recent_dates = sorted(
        chat_dates,
        key=lambda d: datetime.strptime(d, "%d-%m-%Y"),
        reverse=True
    )

    for date in recent_dates[:5]:

        message_count = sum(
            1 for item in history_data
            if item["time"].split(" ")[0] == date
        )

        tk.Label(
            activity_frame,
            text=f"📅  {date}       {message_count} messages",
            font=("Arial", 10),
            bg="#F5F0FF",
            fg=TEXT,
            anchor="w",
            padx=12,
            pady=10
        ).pack(fill="x", pady=3)

else:

    tk.Label(
        activity_frame,
        text="No recent conversations yet. Start chatting!",
        font=("Arial", 10),
        bg=WHITE,
        fg=GREY
    ).pack(anchor="w")




# ==================================================
# 19. MOUSE WHEEL SCROLLING
# ==================================================

def handle_mousewheel(event):

    x, y = root.winfo_pointerxy()

    # Check pointer position relative to chat panel
    chat_x = chat_canvas.winfo_rootx()
    chat_y = chat_canvas.winfo_rooty()

    chat_inside = (
        chat_x <= x < chat_x + chat_canvas.winfo_width()
        and chat_y <= y < chat_y + chat_canvas.winfo_height()
    )

    # Check pointer position relative to topics panel
    topics_x = topics_canvas.winfo_rootx()
    topics_y = topics_canvas.winfo_rooty()

    topics_inside = (
        topics_x <= x < topics_x + topics_canvas.winfo_width()
        and topics_y <= y < topics_y + topics_canvas.winfo_height()
    )

    scroll_amount = -1 if event.delta > 0 else 1

    if chat_inside:
        chat_canvas.yview_scroll(scroll_amount * 3, "units")

    elif topics_inside:
        topics_canvas.yview_scroll(scroll_amount * 3, "units")


root.bind_all("<MouseWheel>", handle_mousewheel)


# ==================================================
# 20. FOOTER
# ==================================================

footer = tk.Label(
    content,
    text="ChatMate © 2026  |  Built with Python & Tkinter",
    font=("Arial", 9),
    bg=BG,
    fg=GREY
)

footer.pack(side="bottom", pady=7)



# ==================================================
# PAGE NAVIGATION
# ==================================================

def show_dashboard():
    body.pack_forget()
    help_page.pack_forget()
    settings_content.pack_forget()

    dashboard_page.pack(fill="both", expand=True)
    header_title.config(text="Dashboard")


def show_new_chat():
    dashboard_page.pack_forget()
    help_page.pack_forget()
    settings_content.pack_forget()

    body.pack(fill="both", expand=True)
    header_title.config(text="New Chat")


def show_help_centre():
    dashboard_page.pack_forget()
    body.pack_forget()
    settings_content.pack_forget()

    help_page.pack(fill="both", expand=True)
    header_title.config(text="Help Centre")


def show_settings():
    dashboard_page.pack_forget()
    body.pack_forget()
    help_page.pack_forget()

    settings_page.pack(fill="both", expand=True)

    header_title.config(text="Settings")


def start_new_chat():


    clear_chat()
    show_new_chat()



# ================= SETTINGS PAGE =================

settings_heading = tk.Label(
    settings_content,
    text="Customize Your ChatMate ⚙️",
    font=("Arial", 22, "bold"),
    bg=BG,
    fg=TEXT
)
settings_heading.pack(anchor="w", padx=25, pady=(20, 5))

settings_subtitle = tk.Label(
    settings_content,
    text="Manage your chatbot experience and preferences.",
    font=("Arial", 11),
    bg=BG,
    fg=GREY
)
settings_subtitle.pack(anchor="w", padx=25, pady=(0, 20))


def create_settings_card(parent, icon, title, description):
    card = tk.Frame(
        parent,
        bg=WHITE,
        highlightbackground="#E5DDF5",
        highlightthickness=1
    )
    card.pack(fill="x", padx=25, pady=8)

    tk.Label(
        card,
        text=icon,
        font=("Arial", 22),
        bg=WHITE
    ).pack(side="left", padx=20, pady=15)

    text_frame = tk.Frame(card, bg=WHITE)
    text_frame.pack(side="left", fill="x", expand=True, pady=12)

    tk.Label(
        text_frame,
        text=title,
        font=("Arial", 13, "bold"),
        bg=WHITE,
        fg=TEXT
    ).pack(anchor="w")

    tk.Label(
        text_frame,
        text=description,
        font=("Arial", 10),
        bg=WHITE,
        fg=GREY
    ).pack(anchor="w", pady=(4, 0))


# Appearance controls

appearance_frame = tk.Frame(settings_content, bg=WHITE)
appearance_frame.pack(fill="x", padx=25, pady=15)

tk.Label(
    appearance_frame,
    text="Choose Your Theme",
    font=("Arial", 14, "bold"),
    bg=WHITE,
    fg=TEXT
).pack(anchor="w", padx=20, pady=(15, 5))

selected_theme = tk.StringVar(value="Lavender Dream")

theme_dropdown = tk.OptionMenu(
    appearance_frame,
    selected_theme,
    *THEMES.keys(),
    command=apply_theme
)

theme_dropdown.config(
    font=("Arial", 11),
    bg=LIGHT_PURPLE,
    fg=TEXT,
    relief="flat",
    width=20
)

theme_dropdown.pack(anchor="w", padx=20, pady=(5, 15))


create_settings_card(
    settings_content,
    "🎨",
    "Appearance",
    "Customize your theme, font size and chat interface."
)

create_settings_card(
    settings_content,
    "💬",
    "Chat Preferences",
    "Manage timestamps, Enter key and welcome messages."
)

create_settings_card(
    settings_content,
    "📚",
    "History & Data",
    "Manage saved conversations and chat history."
)

create_settings_card(
    settings_content,
    "🤖",
    "About ChatMate",
    "Learn more about your rule-based chatbot."
)



# Font Size Settings

font_frame = tk.Frame(settings_content, bg=WHITE)
font_frame.pack(fill="x", padx=25, pady=10)

tk.Label(
    font_frame,
    text="Font Size",
    font=("Arial", 14, "bold"),
    bg=WHITE,
    fg=TEXT
).pack(anchor="w", padx=20, pady=(15, 5))

selected_font = tk.StringVar(value="Medium")

font_dropdown = tk.OptionMenu(
    font_frame,
    selected_font,
    "Small",
    "Medium",
    "Large",
    command=apply_font_size
)

font_dropdown.config(
    font=("Arial", 11),
    bg=LIGHT_PURPLE,
    fg=TEXT,
    relief="flat",
    width=20
)

font_dropdown.pack(anchor="w", padx=20, pady=(5, 15))



# ==================================================
# 21. SIDEBAR ACTIONS
# ==================================================

dashboard_btn.config(command=show_dashboard)

new_chat_btn.config(command=start_new_chat)

history_btn.config(command=show_history)

help_btn.config(command=show_help_centre)

settings_btn.config(command=show_settings)

# ==================================================
# 22. START APPLICATION
# ==================================================

# Open Dashboard when application starts
show_dashboard()
root.mainloop()