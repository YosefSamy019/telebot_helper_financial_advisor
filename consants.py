# Commands

CMD_START = 'start'
CMD_HELP = 'help'
CMD_GENERATE_REPORT = 'generate_report'
CMD_SHOW_DATA = 'show_data'
CMD_SHOW_CSV = 'show_csv'


def get_all_cmd():
    return [CMD_START, CMD_GENERATE_REPORT, CMD_SHOW_DATA, CMD_SHOW_CSV, CMD_HELP]


# URLS

NG_ROK = "https://d14164e57f7b.ngrok-free.app  ".strip()

# Admins
ADMINS_IDs = [
    7274028361,  # Youssef Samy
]

# Strings

WELCOME_MESSAGE = """
👋 Hi there!  
I’m your Financial Advisor Telegram Bot 🤖💰  
You can chat with me using text or voice messages 🎙️

Here’s what I can help you with:
• ➕ Add a new data entry  
• ❓ Ask about your stored financial data  
• 📊 Show your data  
• 📝 Generate financial reports  
• 📂 View all data entries  
• 📄 Export or show your CSV file  

Let’s manage your money smarter! 🚀
"""

WELCOME_ADMIN_MESSAGE = """
👑 Welcome, Admin!  
You have extra authority and advanced controls here 🔐  
Ready to take full control? ⚙️
"""
