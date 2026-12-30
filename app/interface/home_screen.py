class HomeScreen:

    def __init__(self):
        self.title = "ZERO VOICE AI"
        self.welcome = "مرحباً بك في عالم الأصوات"

    def get_menu(self):
        return [
            "اختيار الشخصية الصوتية",
            "تسجيل الصوت",
            "تحويل الصوت",
            "الصوت المباشر",
            "الإعدادات",
            "حول التطبيق"
        ]
