"""NOVA BANK — Banking Management System (GUI-only SRM APP project).

Run: python Banking_Management_Premium_GUI.py
Login: demo / demo123
No external packages, database, network, or real money movement are used.
All actions are SIMULATED and reset when the application closes.
"""

import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
from datetime import datetime, timedelta


BG = '#F4F6FB'
WHITE = '#FFFFFF'
INK = '#17233B'
MUTED = '#77849A'
BORDER = '#E8ECF4'
NAVY = '#10182D'
NAVY_2 = '#1A2542'
PURPLE = '#655CF5'
PURPLE_DARK = '#5146D6'
LAVENDER = '#ECEAFF'
TEAL = '#0D9D83'
MINT = '#DDF8EC'
AMBER = '#B97719'
PALE_AMBER = '#FFF4DF'
RED = '#C34B5A'
PALE_RED = '#FFF0F2'
FONT = 'Segoe UI'


def money(amount):
    return f'₹{abs(amount):,.2f}'


def flat_button(parent, text, command, bg=PURPLE, fg=WHITE, padx=18, pady=11,
                font_size=10, bold=True, hover=None):
    btn = tk.Label(parent, text=text, bg=bg, fg=fg, cursor='hand2',
                   font=(FONT, font_size, 'bold' if bold else 'normal'),
                   padx=padx, pady=pady)
    btn.bind('<Button-1>', lambda _event: command())
    hover_color = hover if hover else bg
    btn.bind('<Enter>', lambda _event: btn.configure(bg=hover_color))
    btn.bind('<Leave>', lambda _event: btn.configure(bg=bg))
    return btn


def title(parent, text, size=16, color=INK, bold=True, bg=WHITE):
    return tk.Label(parent, text=text, bg=bg, fg=color,
                    font=(FONT, size, 'bold' if bold else 'normal'), anchor='w')


def caption(parent, text, color=MUTED, size=10, bg=WHITE):
    return title(parent, text, size=size, color=color, bold=False, bg=bg)


def panel(parent, padding=18):
    frame = tk.Frame(parent, bg=WHITE, highlightbackground=BORDER, highlightthickness=1)
    inner = tk.Frame(frame, bg=WHITE)
    inner.pack(fill='both', expand=True, padx=padding, pady=padding)
    return frame, inner


def separator(parent):
    tk.Frame(parent, bg=BORDER, height=1).pack(fill='x', pady=12)


def field(parent, label, default='', secret=False):
    title(parent, label, 10).pack(anchor='w', pady=(0, 6))
    var = tk.StringVar(value=default)
    entry = tk.Entry(parent, textvariable=var, font=(FONT, 12), fg=INK,
                     bg='#FAFBFE', relief='flat', highlightthickness=1,
                     highlightbackground=BORDER, highlightcolor=PURPLE,
                     show='•' if secret else '')
    entry.pack(fill='x', ipady=10, pady=(0, 16))
    return var


class NovaBankApp:
    def __init__(self, root):
        self.root = root
        self.root.title('NOVA BANK  |  Premium Banking GUI  |  SRM APP Project')
        self.root.geometry('1320x805')
        self.root.minsize(1070, 660)
        self.root.configure(bg=BG)

        self.balance = 152480.50
        self.credit_due = 12840.00
        self.credit_max = 100000.00
        self.hide_money = False
        self.notifications = True
        self.current_page = 'Dashboard'
        self.cards = {
            'Debit Card': {'number': '4821  ••••  ••••  0942', 'holder': 'ALEX MORGAN',
                           'expires': '08/29', 'frozen': False, 'online': True,
                           'contactless': True, 'international': False, 'limit': 50000.0},
            'Credit Card': {'number': '5128  ••••  ••••  7018', 'holder': 'ALEX MORGAN',
                            'expires': '04/30', 'frozen': False, 'online': True,
                            'contactless': True, 'international': False, 'limit': 75000.0},
        }
        self.selected_card = 'Debit Card'
        today = datetime.now()
        sample = [
            (0, 'Freshmart Grocery', 'Shopping', -1899.0, 'Debit Card'),
            (1, 'Monthly Salary', 'Income', 72000.0, 'Bank Account'),
            (3, 'Cafe Fern', 'Food & Drinks', -425.0, 'Debit Card'),
            (5, 'Netflix Subscription', 'Subscriptions', -649.0, 'Debit Card'),
            (8, 'Electricity Bill', 'Utilities', -2180.0, 'Bank Account'),
            (11, 'Online Shopping', 'Shopping', -3599.0, 'Credit Card'),
            (15, 'ATM Withdrawal', 'Cash', -2500.0, 'Bank Account'),
        ]
        self.transactions = [
            {'date': today - timedelta(days=days), 'name': name, 'category': category,
             'amount': amount, 'method': method, 'status': 'Completed'}
            for days, name, category, amount, method in sample
        ]
        self.mandates = [
            {'name': 'Netflix Premium', 'category': 'Entertainment', 'amount': 649.0,
             'day': 12, 'active': True, 'last_paid': None},
            {'name': 'Electricity Board', 'category': 'Utilities', 'amount': 2180.0,
             'day': 18, 'active': True, 'last_paid': None},
            {'name': 'Gym Membership', 'category': 'Fitness', 'amount': 1499.0,
             'day': 25, 'active': False, 'last_paid': None},
        ]
        self.goals = [
            {'name': 'Dream Vacation', 'target': 120000.0, 'saved': 38500.0, 'color': PURPLE},
            {'name': 'Emergency Fund', 'target': 200000.0, 'saved': 92000.0, 'color': TEAL},
            {'name': 'New Laptop', 'target': 95000.0, 'saved': 61000.0, 'color': '#D08C3F'},
        ]
        self.login_screen()

    def display_amount(self, amount):
        return '₹ •••••••' if self.hide_money else money(amount)

    def clear(self, bg=BG):
        self.root.unbind_all('<MouseWheel>')
        for child in self.root.winfo_children():
            child.destroy()
        self.root.configure(bg=bg)

    def login_screen(self):
        self.clear(NAVY)
        left = tk.Frame(self.root, bg=NAVY)
        left.place(relx=0, rely=0, relwidth=0.53, relheight=1)
        right = tk.Frame(self.root, bg=BG)
        right.place(relx=0.53, rely=0, relwidth=0.47, relheight=1)

        tk.Label(left, text='✦  NOVA BANK', fg=WHITE, bg=NAVY,
                 font=(FONT, 20, 'bold')).pack(anchor='nw', padx=72, pady=(65, 0))
        tk.Label(left, text='Banking, but\nbeyond ordinary.', justify='left',
                 fg=WHITE, bg=NAVY, font=(FONT, 37, 'bold')).pack(anchor='w', padx=72, pady=(96, 13))
        tk.Label(left, text='Your money. Your rules. One beautifully simple space.',
                 fg='#A9B8D8', bg=NAVY, font=(FONT, 12)).pack(anchor='w', padx=72)

        preview = tk.Canvas(left, width=440, height=215, bg=NAVY, highlightthickness=0)
        preview.pack(anchor='w', padx=72, pady=(53, 0))
        self.paint_card(preview, 440, 215, False, 'Debit Card')
        tk.Label(left, text='●   256-bit feel     ●   Live demo controls     ●   Zero real transactions',
                 fg='#8F9FC0', bg=NAVY, font=(FONT, 9)).pack(anchor='w', padx=72, pady=(31, 0))

        form = tk.Frame(right, bg=WHITE, highlightbackground=BORDER, highlightthickness=1)
        form.place(relx=0.5, rely=0.5, anchor='center', width=410, height=435)
        tk.Label(form, text='WELCOME BACK', bg=WHITE, fg=PURPLE,
                 font=(FONT, 10, 'bold')).pack(anchor='w', padx=38, pady=(39, 6))
        title(form, 'Sign in to Nova', 23).pack(anchor='w', padx=38)
        caption(form, 'Your banking dashboard is one click away.').pack(anchor='w', padx=38, pady=(6, 24))
        fields = tk.Frame(form, bg=WHITE)
        fields.pack(fill='x', padx=38)
        user = field(fields, 'USERNAME', 'demo')
        passwd = field(fields, 'PASSWORD', 'demo123', secret=True)

        def authenticate():
            if user.get().strip() == 'demo' and passwd.get() == 'demo123':
                self.show_page('Dashboard')
            else:
                messagebox.showerror('Sign in failed', 'Use the demo credentials: demo / demo123')
        flat_button(form, 'Sign in  →', authenticate, padx=120, pady=13,
                    hover=PURPLE_DARK).pack(pady=(0, 18))
        caption(form, 'DEMO LOGIN:  demo  /  demo123', size=9).pack()
        self.root.bind('<Return>', lambda _event: authenticate())

    def show_page(self, page):
        self.root.unbind('<Return>')
        self.current_page = page
        self.clear(BG)
        shell = tk.Frame(self.root, bg=BG)
        shell.pack(fill='both', expand=True)
        self.sidebar = tk.Frame(shell, bg=NAVY, width=235)
        self.sidebar.pack(side='left', fill='y')
        self.sidebar.pack_propagate(False)
        self.build_sidebar()
        body = tk.Frame(shell, bg=BG)
        body.pack(side='left', fill='both', expand=True)
        self.build_header(body, page)
        canvas = tk.Canvas(body, bg=BG, highlightthickness=0)
        scroll = ttk.Scrollbar(body, orient='vertical', command=canvas.yview)
        canvas.configure(yscrollcommand=scroll.set)
        scroll.pack(side='right', fill='y')
        canvas.pack(side='left', fill='both', expand=True)
        self.content = tk.Frame(canvas, bg=BG)
        window = canvas.create_window((0, 0), window=self.content, anchor='nw')
        self.content.bind('<Configure>', lambda _e: canvas.configure(scrollregion=canvas.bbox('all')))
        canvas.bind('<Configure>', lambda e: canvas.itemconfigure(window, width=e.width))

        def wheel(event):
            canvas.yview_scroll(-1 * int(event.delta / 120), 'units')
        self.root.bind_all('<MouseWheel>', wheel)
        wrapper = tk.Frame(self.content, bg=BG)
        wrapper.pack(fill='both', expand=True, padx=29, pady=25)
        self.page_body = wrapper
        pages = {
            'Dashboard': self.page_dashboard,
            'My Cards': self.page_cards,
            'Payments': self.page_payments,
            'AutoPay': self.page_autopay,
            'Transactions': self.page_transactions,
            'Savings Goals': self.page_goals,
            'Insights': self.page_insights,
            'Settings': self.page_settings,
        }
        pages[page]()
        tk.Label(self.content, text='NOVA BANK  •  UNIVERSITY PROJECT DEMO  •  No real financial services',
                 bg=BG, fg='#98A2B3', font=(FONT, 9)).pack(pady=(3, 20))

    def build_sidebar(self):
        tk.Label(self.sidebar, text='✦ NOVA BANK', bg=NAVY, fg=WHITE,
                 font=(FONT, 19, 'bold')).pack(anchor='w', padx=24, pady=(35, 6))
        tk.Label(self.sidebar, text='THE FUTURE OF FINANCE', bg=NAVY, fg='#8291B3',
                 font=(FONT, 8, 'bold')).pack(anchor='w', padx=26, pady=(0, 34))
        tk.Label(self.sidebar, text='YOUR WORKSPACE', bg=NAVY, fg='#8592AF',
                 font=(FONT, 9, 'bold')).pack(anchor='w', padx=25, pady=(0, 11))
        nav = [('▦', 'Dashboard'), ('▣', 'My Cards'), ('↗', 'Payments'),
               ('◷', 'AutoPay'), ('☷', 'Transactions'), ('◈', 'Savings Goals'),
               ('▥', 'Insights'), ('⚙', 'Settings')]
        for symbol, label in nav:
            active = label == self.current_page
            bg = NAVY_2 if active else NAVY
            fg = WHITE if active else '#AFBCD4'
            row = tk.Frame(self.sidebar, bg=bg, cursor='hand2')
            row.pack(fill='x', padx=13, pady=3)
            if active:
                tk.Frame(row, bg='#A69EFF', width=3).pack(side='left', fill='y')
            icon = tk.Label(row, text=symbol, bg=bg, fg='#BAB4FF' if active else fg,
                            font=(FONT, 15), width=3)
            icon.pack(side='left', padx=(8, 2), pady=11)
            word = tk.Label(row, text=label, bg=bg, fg=fg,
                            font=(FONT, 10, 'bold' if active else 'normal'))
            word.pack(side='left')
            for item in (row, icon, word):
                item.bind('<Button-1>', lambda _e, p=label: self.show_page(p))
            if not active:
                def enter(_event, widgets=(row, icon, word)):
                    for item in widgets:
                        item.configure(bg=NAVY_2)
                def leave(_event, widgets=(row, icon, word)):
                    for item in widgets:
                        item.configure(bg=NAVY)
                for item in (row, icon, word):
                    item.bind('<Enter>', enter)
                    item.bind('<Leave>', leave)
        tk.Frame(self.sidebar, bg=NAVY).pack(fill='both', expand=True)
        bot = tk.Frame(self.sidebar, bg=NAVY_2)
        bot.pack(fill='x', padx=13, pady=24)
        tk.Label(bot, text='AM', fg=WHITE, bg=PURPLE,
                 font=(FONT, 12, 'bold'), width=4, height=2).pack(side='left', padx=10, pady=12)
        who = tk.Frame(bot, bg=NAVY_2)
        who.pack(side='left', pady=13)
        title(who, 'Alex Morgan', 10, WHITE, bg=NAVY_2).pack(anchor='w')
        caption(who, 'Premium member', '#A5B3CE', 9, NAVY_2).pack(anchor='w')

    def build_header(self, body, page):
        bar = tk.Frame(body, bg=WHITE, height=77, highlightbackground=BORDER, highlightthickness=1)
        bar.pack(fill='x')
        bar.pack_propagate(False)
        group = tk.Frame(bar, bg=WHITE)
        group.pack(side='left', padx=30, pady=14)
        title(group, page, 20).pack(anchor='w')
        caption(group, 'Your finances, clearly in focus', size=9).pack(anchor='w')
        right = tk.Frame(bar, bg=WHITE)
        right.pack(side='right', padx=30)
        tk.Label(right, text='● DEMO MODE', bg=MINT, fg=TEAL, padx=11, pady=7,
                 font=(FONT, 9, 'bold')).pack(side='left', padx=7)
        flat_button(right, '🔔', self.notification_click, bg='#F1F3F9', fg=INK,
                    padx=13, pady=8, font_size=13).pack(side='left', padx=7)
        flat_button(right, 'AM', lambda: self.show_page('Settings'), bg=LAVENDER, fg=PURPLE,
                    padx=12, pady=9).pack(side='left', padx=7)

    def notification_click(self):
        if self.notifications:
            messagebox.showinfo('Notification center',
                                'You’re all caught up!\n\nThis is a demonstration notification center.')
        else:
            messagebox.showinfo('Notifications', 'Notifications are turned off in Settings.')

    def section_heading(self, parent, heading, sub=None):
        title(parent, heading, 17, bg=BG).pack(anchor='w', pady=(0, 5))
        if sub:
            caption(parent, sub, bg=BG).pack(anchor='w', pady=(0, 17))

    def stat_card(self, parent, label, amount, sub, accent=PURPLE, private=True):
        outer, inner = panel(parent, 18)
        caption(inner, label.upper(), size=9).pack(anchor='w')
        amount_txt = self.display_amount(amount) if private else amount
        title(inner, amount_txt, 21).pack(anchor='w', pady=(11, 5))
        title(inner, sub, 9, accent).pack(anchor='w')
        return outer

    def page_dashboard(self):
        h = tk.Frame(self.page_body, bg=BG)
        h.pack(fill='x', pady=(0, 21))
        title(h, 'Good to see you, Alex  ✦', 24, bg=BG).pack(anchor='w')
        caption(h, 'Here is your financial snapshot for today.', bg=BG, size=11).pack(anchor='w', pady=(5, 0))

        stats = tk.Frame(self.page_body, bg=BG)
        stats.pack(fill='x', pady=(0, 18))
        for i in range(4):
            stats.grid_columnconfigure(i, weight=1, uniform='stat')
        values = [
            ('Total balance', self.balance, '↗ Available to spend', TEAL),
            ('Monthly income', 72000.0, '↑ Latest salary credit', TEAL),
            ('Monthly spent', sum(-t['amount'] for t in self.transactions if t['amount'] < 0),
             '↓ Across your accounts', AMBER),
            ('Credit card due', self.credit_due, '◷ Next payment: 18th', PURPLE),
        ]
        for i, item in enumerate(values):
            self.stat_card(stats, *item).grid(row=0, column=i, sticky='nsew', padx=(0 if i == 0 else 6, 0 if i == 3 else 6))

        mid = tk.Frame(self.page_body, bg=BG)
        mid.pack(fill='x')
        mid.grid_columnconfigure(0, weight=3, uniform='mid')
        mid.grid_columnconfigure(1, weight=2, uniform='mid')
        left, left_inner = panel(mid, 18)
        left.grid(row=0, column=0, sticky='nsew', padx=(0, 9))
        right, right_inner = panel(mid, 18)
        right.grid(row=0, column=1, sticky='nsew', padx=(9, 0))
        title(left_inner, 'Your everyday card', 14).pack(anchor='w', pady=(0, 13))
        card = tk.Canvas(left_inner, bg=WHITE, height=225, highlightthickness=0)
        card.pack(fill='x')
        card.bind('<Configure>', lambda e, w=card: self.paint_card(w, e.width, 225, False, 'Debit Card'))
        flat_button(left_inner, 'Manage card controls  →', lambda: self.show_page('My Cards'),
                    bg=LAVENDER, fg=PURPLE, hover='#E2DFFF').pack(anchor='w', pady=(14, 0))

        title(right_inner, 'Quick actions', 14).pack(anchor='w', pady=(0, 16))
        actions = tk.Frame(right_inner, bg=WHITE)
        actions.pack(fill='x')
        actions.grid_columnconfigure(0, weight=1)
        actions.grid_columnconfigure(1, weight=1)
        for i, (label, page) in enumerate([
            ('↗   Send money', 'Payments'), ('＋   Add money', 'Payments'),
            ('◷   AutoPay', 'AutoPay'), ('▣   My cards', 'My Cards'),
        ]):
            flat_button(actions, label, lambda p=page: self.show_page(p),
                        bg='#F3F4FB', fg=INK, padx=12, pady=18, hover=LAVENDER,
                        font_size=10).grid(row=i // 2, column=i % 2, sticky='ew', padx=5, pady=5)
        separator(right_inner)
        title(right_inner, 'Upcoming AutoPay', 11).pack(anchor='w')
        for mandate in self.mandates[:2]:
            row = tk.Frame(right_inner, bg=WHITE)
            row.pack(fill='x', pady=8)
            caption(row, mandate['name'], size=9).pack(side='left')
            title(row, money(mandate['amount']), 10).pack(side='right')
        flat_button(right_inner, 'View mandates  →', lambda: self.show_page('AutoPay'),
                    bg=WHITE, fg=PURPLE, padx=0, pady=5).pack(anchor='w')

        lower = tk.Frame(self.page_body, bg=BG)
        lower.pack(fill='x', pady=(18, 0))
        activity, ai = panel(lower, 18)
        activity.pack(fill='x')
        heading = tk.Frame(ai, bg=WHITE)
        heading.pack(fill='x', pady=(0, 10))
        title(heading, 'Recent activity', 14).pack(side='left')
        flat_button(heading, 'See all →', lambda: self.show_page('Transactions'),
                    bg=WHITE, fg=PURPLE, padx=4, pady=0).pack(side='right')
        for t in self.transactions[:4]:
            self.transaction_row(ai, t)

    def paint_card(self, canvas, w, h, credit=False, kind='Debit Card'):
        """Draw a graphic card using native Tkinter Canvas (no image assets)."""
        if w < 100:
            return
        canvas.delete('all')
        canvas.configure(height=h)
        # horizontal bands create a layered, premium card background
        base = '#22285B' if credit else '#171D43'
        canvas.create_rectangle(2, 2, w - 2, h - 2, fill=base, outline='')
        canvas.create_oval(w * .49, -h * .63, w * 1.34, h * 1.17,
                           fill='#343A8A' if credit else '#293369', outline='')
        canvas.create_oval(w * .67, h * .28, w * 1.38, h * 1.94,
                           fill='#5149B6' if credit else '#36447F', outline='')
        canvas.create_line(w * .73, -8, w * .43, h + 10, fill='#6969AF', width=2)
        canvas.create_text(26, 27, text='✦  NOVA', fill=WHITE,
                           font=(FONT, 15, 'bold'), anchor='w')
        canvas.create_text(w - 25, 28, text='PLATINUM' if credit else 'PREMIUM',
                           fill='#D5DAFA', font=(FONT, 10, 'bold'), anchor='e')
        canvas.create_rectangle(30, 69, 66, 93, fill='#E6CCA0', outline='#E6CCA0')
        canvas.create_line(43, 69, 43, 93, fill='#AD9066')
        canvas.create_line(30, 81, 66, 81, fill='#AD9066')
        canvas.create_text(27, h * .58, text=self.cards[kind]['number'], fill=WHITE,
                           font=(FONT, 17, 'bold'), anchor='w')
        canvas.create_text(27, h - 43, text='CARD HOLDER', fill='#BCC6E8',
                           font=(FONT, 8, 'bold'), anchor='w')
        canvas.create_text(27, h - 24, text=self.cards[kind]['holder'], fill=WHITE,
                           font=(FONT, 11, 'bold'), anchor='w')
        canvas.create_text(w - 108, h - 42, text='EXPIRES', fill='#BCC6E8',
                           font=(FONT, 8, 'bold'), anchor='w')
        canvas.create_text(w - 108, h - 23, text=self.cards[kind]['expires'], fill=WHITE,
                           font=(FONT, 10, 'bold'), anchor='w')
        canvas.create_oval(w - 59, h - 42, w - 27, h - 10, fill='#F0D89A', outline='')
        canvas.create_oval(w - 43, h - 42, w - 11, h - 10, fill='#E9A884', outline='')
        if self.cards[kind]['frozen']:
            canvas.create_rectangle(2, 2, w - 2, h - 2, fill='#10162B', stipple='gray50', outline='')
            canvas.create_text(w / 2, h / 2, text='❄  CARD FROZEN', fill=WHITE,
                               font=(FONT, 18, 'bold'))

    def toggle_item(self, parent, heading, desc, enabled, command):
        line = tk.Frame(parent, bg=WHITE)
        line.pack(fill='x', pady=11)
        detail = tk.Frame(line, bg=WHITE)
        detail.pack(side='left', fill='x', expand=True)
        title(detail, heading, 11).pack(anchor='w')
        caption(detail, desc, size=9).pack(anchor='w', pady=(3, 0))
        text_label = 'ON  ●' if enabled else '○  OFF'
        flat_button(line, text_label, command,
                    bg=MINT if enabled else '#EFF1F6', fg=TEAL if enabled else MUTED,
                    padx=14, pady=9, font_size=9).pack(side='right')
        separator(parent)

    def page_cards(self):
        self.section_heading(self.page_body, 'Cards & controls',
                             'Freeze a card instantly, manage payments and set your own limits.')
        choice = tk.Frame(self.page_body, bg=BG)
        choice.pack(fill='x', pady=(0, 15))
        for kind in self.cards:
            chosen = kind == self.selected_card
            flat_button(choice, kind, lambda k=kind: self.select_card(k),
                        bg=PURPLE if chosen else WHITE, fg=WHITE if chosen else INK,
                        padx=28, pady=12).pack(side='left', padx=(0, 9))

        area = tk.Frame(self.page_body, bg=BG)
        area.pack(fill='x')
        area.grid_columnconfigure(0, weight=3)
        area.grid_columnconfigure(1, weight=2)
        a, ai = panel(area, 21)
        a.grid(row=0, column=0, sticky='nsew', padx=(0, 9))
        b, bi = panel(area, 21)
        b.grid(row=0, column=1, sticky='nsew', padx=(9, 0))
        kind = self.selected_card
        data = self.cards[kind]
        title(ai, kind, 15).pack(anchor='w')
        caption(ai, 'Virtual card • Demo details only').pack(anchor='w', pady=(3, 15))
        canvas = tk.Canvas(ai, bg=WHITE, height=260, highlightthickness=0)
        canvas.pack(fill='x')
        canvas.bind('<Configure>', lambda e, w=canvas, k=kind:
                    self.paint_card(w, e.width, 260, k == 'Credit Card', k))
        bottom = tk.Frame(ai, bg=WHITE)
        bottom.pack(fill='x', pady=(19, 0))
        self.info_pair(bottom, 'Card status', 'Frozen' if data['frozen'] else 'Active', stacked=False)
        self.info_pair(bottom, 'Daily spending limit', money(data['limit']), stacked=False)
        flat_button(ai, 'Adjust spending limit', self.adjust_limit,
                    bg=LAVENDER, fg=PURPLE, hover='#E2DFFF').pack(anchor='w', pady=(16, 0))
        if kind == 'Credit Card':
            separator(ai)
            title(ai, 'Outstanding bill: ' + self.display_amount(self.credit_due), 12).pack(anchor='w')
            caption(ai, 'Total approved credit: ' + money(self.credit_max)).pack(anchor='w', pady=(4, 12))
            flat_button(ai, 'Pay credit card bill', self.pay_credit_bill).pack(anchor='w')

        title(bi, 'Security controls', 15).pack(anchor='w')
        caption(bi, 'Changes are reflected in this demo session.').pack(anchor='w', pady=(5, 20))
        controls = [
            ('frozen', 'Card freeze', 'Block simulated card transactions when ON'),
            ('online', 'Online transactions', 'Control shopping and e-commerce payments'),
            ('contactless', 'Contactless tap & pay', 'Enable or disable tap payments'),
            ('international', 'International usage', 'Manage overseas spending'),
        ]
        for key, label, desc in controls:
            self.toggle_item(bi, label, desc, data[key],
                             lambda k=key: self.toggle_card(k))
        tk.Label(bi, text='SECURITY TIP', bg=PALE_AMBER, fg=AMBER,
                 font=(FONT, 9, 'bold'), padx=12, pady=7).pack(anchor='w', pady=(9, 5))
        caption(bi, 'Card numbers are fictional. No actual card is connected.', size=9).pack(anchor='w')

    def select_card(self, kind):
        self.selected_card = kind
        self.show_page('My Cards')

    def toggle_card(self, key):
        current = self.cards[self.selected_card]
        current[key] = not current[key]
        self.show_page('My Cards')

    def adjust_limit(self):
        card = self.cards[self.selected_card]
        new = simpledialog.askfloat('Spending limit',
                                    'Enter a new demo daily spending limit (₹500 to ₹2,00,000):',
                                    parent=self.root, minvalue=500, maxvalue=200000,
                                    initialvalue=card['limit'])
        if new is not None:
            card['limit'] = round(new, 2)
            self.show_page('My Cards')

    def pay_credit_bill(self):
        if self.credit_due <= 0:
            messagebox.showinfo('All paid', 'Your simulated credit card bill is already paid.')
            return
        amount = simpledialog.askfloat('Credit card bill',
                                       'Bill due: ' + money(self.credit_due) + '\nHow much would you like to pay?',
                                       parent=self.root, minvalue=0.01, initialvalue=self.credit_due)
        if amount is None:
            return
        if amount > self.credit_due or amount > self.balance:
            messagebox.showerror('Payment not possible', 'Amount exceeds the bill due or available balance.')
            return
        self.balance -= amount
        self.credit_due = round(self.credit_due - amount, 2)
        self.add_transaction('Credit Card Bill Payment', 'Card Payment', -amount, 'Bank Account')
        messagebox.showinfo('Demo payment', 'Simulated bill payment completed!')
        self.show_page('My Cards')

    def info_pair(self, parent, name, value, stacked=True):
        row = tk.Frame(parent, bg=WHITE)
        row.pack(fill='x', pady=7)
        caption(row, name, size=10).pack(side='top' if stacked else 'left', anchor='w')
        title(row, value, 11).pack(side='top' if stacked else 'right', anchor='w')

    def page_payments(self):
        self.section_heading(self.page_body, 'Move money your way',
                             'Transfer, deposit or withdraw — safely simulated inside this app.')
        tabs = tk.Frame(self.page_body, bg=BG)
        tabs.pack(fill='x', pady=(0, 16))
        selected = tk.StringVar(value='Transfer')
        outer, inside = panel(self.page_body, 27)
        outer.pack(fill='x')
        form_host = tk.Frame(inside, bg=WHITE)

        def draw_form():
            for child in form_host.winfo_children():
                child.destroy()
            mode = selected.get()
            title(form_host, f'{mode} money', 19).pack(anchor='w', pady=(0, 6))
            caption(form_host, 'Only the in-memory sample balance will change.').pack(anchor='w', pady=(0, 22))
            if mode == 'Transfer':
                recipient = field(form_host, 'BENEFICIARY NAME', 'Jordan Smith')
                number = field(form_host, 'BENEFICIARY ACCOUNT NUMBER', '123456789012')
                code = field(form_host, 'IFSC CODE', 'NOVA0001234')
            else:
                recipient = number = code = None
            amount = field(form_host, 'AMOUNT (₹)', '1000')
            note = field(form_host, 'DESCRIPTION / REMARKS (OPTIONAL)', 'Demo banking operation')

            def submit():
                try:
                    value = float(amount.get().replace(',', '').strip())
                    if not 0 < value <= 1000000 or value != value or value == float('inf'):
                        raise ValueError
                except ValueError:
                    messagebox.showerror('Invalid amount', 'Enter an amount between ₹0.01 and ₹10,00,000.')
                    return
                if mode == 'Transfer':
                    if not recipient.get().strip() or not number.get().isdigit() or not 9 <= len(number.get()) <= 18:
                        messagebox.showerror('Invalid beneficiary', 'Enter a name and a 9–18 digit account number.')
                        return
                    if not code.get().strip():
                        messagebox.showerror('Invalid IFSC', 'Please enter a demo IFSC code.')
                        return
                if mode in ('Transfer', 'Withdraw') and value > self.balance:
                    messagebox.showerror('Insufficient funds', 'Not enough simulated account balance.')
                    return
                self.balance += value if mode == 'Deposit' else -value
                memo = note.get().strip()
                name = (f'Transfer to {recipient.get().strip()}' if mode == 'Transfer'
                        else f'{mode} - {memo[:24]}' if memo else mode)
                self.add_transaction(name, mode, value if mode == 'Deposit' else -value, 'Bank Account')
                messagebox.showinfo('Simulated ' + mode.lower(),
                                    f'{mode} of {money(value)} completed in demo mode.\n\nNo real money moved.')
                self.show_page('Dashboard')
            flat_button(form_host, 'Confirm ' + mode + '  →', submit, padx=27,
                        hover=PURPLE_DARK).pack(anchor='w', pady=(4, 6))

        for mode in ['Transfer', 'Deposit', 'Withdraw']:
            flat_button(tabs, mode, lambda m=mode: choose(m), bg=WHITE, fg=INK,
                        padx=28, pady=11).pack(side='left', padx=(0, 9))
        form_host.pack(fill='x')

        def choose(mode):
            selected.set(mode)
            for widget in tabs.winfo_children():
                chosen = widget.cget('text') == mode
                widget.configure(bg=PURPLE if chosen else WHITE,
                                 fg=WHITE if chosen else INK)
            draw_form()
        choose('Transfer')

        caption(self.page_body, 'SECURITY NOTE: Never enter real banking credentials into this demo.',
                bg=BG, size=10).pack(anchor='w', pady=15)

    def add_transaction(self, name, category, amount, method):
        self.transactions.insert(0, {'date': datetime.now(), 'name': name,
                                     'category': category, 'amount': round(amount, 2),
                                     'method': method, 'status': 'Completed'})

    def page_autopay(self):
        self.section_heading(self.page_body, 'AutoPay subscriptions',
                             'One space for recurring bills, mandates and scheduled payments.')
        top = tk.Frame(self.page_body, bg=BG)
        top.pack(fill='x', pady=(0, 16))
        top.grid_columnconfigure(0, weight=1)
        top.grid_columnconfigure(1, weight=1)
        top.grid_columnconfigure(2, weight=1)
        active = [m for m in self.mandates if m['active']]
        stats = [('ACTIVE MANDATES', str(len(active)), 'Ready for upcoming cycles'),
                 ('MONTHLY COMMITMENT', money(sum(m['amount'] for m in active)), 'Estimated recurring spend'),
                 ('TOTAL MANDATES', str(len(self.mandates)), 'Manage or pause anytime')]
        for i, (label, value, sub) in enumerate(stats):
            box, body = panel(top)
            box.grid(row=0, column=i, sticky='nsew', padx=(0 if i == 0 else 7, 0 if i == 2 else 7))
            caption(body, label, size=9).pack(anchor='w')
            title(body, value, 22).pack(anchor='w', pady=12)
            caption(body, sub, size=9).pack(anchor='w')
        holder, inner = panel(self.page_body, 20)
        holder.pack(fill='x')
        bar = tk.Frame(inner, bg=WHITE)
        bar.pack(fill='x', pady=(0, 15))
        title(bar, 'Your recurring payments', 15).pack(side='left')
        flat_button(bar, '＋  Add AutoPay', self.add_mandate_dialog,
                    hover=PURPLE_DARK).pack(side='right')
        if not self.mandates:
            caption(inner, 'No AutoPay mandates yet. Add one to get started.').pack(pady=30)
        for i, mandate in enumerate(self.mandates):
            row = tk.Frame(inner, bg=WHITE)
            row.pack(fill='x', pady=12)
            dot = tk.Label(row, text=mandate['name'][:1].upper(), fg=PURPLE,
                           bg=LAVENDER, font=(FONT, 15, 'bold'), width=3, height=2)
            dot.pack(side='left', padx=(0, 15))
            desc = tk.Frame(row, bg=WHITE)
            desc.pack(side='left', fill='x', expand=True)
            title(desc, mandate['name'], 12).pack(anchor='w')
            caption(desc, f"{mandate['category']}  •  Due on day {mandate['day']} each month",
                    size=9).pack(anchor='w', pady=(4, 0))
            button_area = tk.Frame(row, bg=WHITE)
            button_area.pack(side='right')
            title(button_area, money(mandate['amount']), 12).pack(side='left', padx=12)
            flat_button(button_area, 'Active' if mandate['active'] else 'Paused',
                        lambda item=mandate: self.toggle_mandate(item),
                        bg=MINT if mandate['active'] else '#EFF1F6',
                        fg=TEAL if mandate['active'] else MUTED,
                        padx=10, pady=8, font_size=9).pack(side='left', padx=5)
            flat_button(button_area, 'Pay now', lambda item=mandate: self.pay_mandate(item),
                        bg=LAVENDER, fg=PURPLE, padx=10, pady=8, font_size=9).pack(side='left', padx=5)
            flat_button(button_area, '✕', lambda item=mandate: self.delete_mandate(item),
                        bg=PALE_RED, fg=RED, padx=10, pady=8, font_size=10).pack(side='left', padx=5)
            if i < len(self.mandates) - 1:
                separator(inner)
        caution = tk.Frame(self.page_body, bg=PALE_AMBER)
        caution.pack(fill='x', pady=(18, 0))
        tk.Label(caution, text='◷  AutoPay is simulated: payments never execute automatically or reach a real bank.',
                 bg=PALE_AMBER, fg=AMBER, font=(FONT, 10), padx=18, pady=14).pack(anchor='w')

    def toggle_mandate(self, mandate):
        mandate['active'] = not mandate['active']
        self.show_page('AutoPay')

    def delete_mandate(self, mandate):
        if messagebox.askyesno('Remove mandate', f"Remove the demo mandate for {mandate['name']}?"):
            self.mandates.remove(mandate)
            self.show_page('AutoPay')

    def pay_mandate(self, mandate):
        if not mandate['active']:
            messagebox.showwarning('Mandate paused', 'Activate this mandate before using Pay now.')
            return
        if mandate['amount'] > self.balance:
            messagebox.showerror('Not enough funds', 'Insufficient demo balance.')
            return
        if messagebox.askyesno('Simulate payment',
                               f"Simulate an AutoPay payment of {money(mandate['amount'])} to {mandate['name']}?"):
            self.balance -= mandate['amount']
            mandate['last_paid'] = datetime.now()
            self.add_transaction('AutoPay - ' + mandate['name'], 'AutoPay',
                                 -mandate['amount'], 'Bank Account')
            messagebox.showinfo('Demo payment', 'Simulated AutoPay payment recorded.')
            self.show_page('AutoPay')

    def add_mandate_dialog(self):
        dialog = tk.Toplevel(self.root)
        dialog.title('Create an AutoPay mandate')
        dialog.geometry('425x475')
        dialog.resizable(False, False)
        dialog.configure(bg=WHITE)
        dialog.transient(self.root)
        dialog.grab_set()
        title(dialog, 'New AutoPay mandate', 19).pack(anchor='w', padx=29, pady=(26, 5))
        caption(dialog, 'This mandate exists only in your demo session.').pack(anchor='w', padx=29, pady=(0, 24))
        body = tk.Frame(dialog, bg=WHITE)
        body.pack(fill='x', padx=29)
        name = field(body, 'MERCHANT / BILL NAME', 'Spotify')
        category = field(body, 'CATEGORY', 'Subscription')
        amount = field(body, 'MONTHLY AMOUNT (₹)', '119')
        day = field(body, 'PAYMENT DAY (1–28)', '15')

        def save():
            try:
                value = float(amount.get())
                due = int(day.get())
                if not 0 < value <= 1000000 or value != value or not 1 <= due <= 28:
                    raise ValueError
            except ValueError:
                messagebox.showerror('Invalid details', 'Use a valid positive amount and a day from 1 to 28.',
                                     parent=dialog)
                return
            if not name.get().strip():
                messagebox.showerror('Missing merchant', 'Enter a merchant or bill name.', parent=dialog)
                return
            self.mandates.append({'name': name.get().strip(),
                                  'category': category.get().strip() or 'Other',
                                  'amount': round(value, 2), 'day': due,
                                  'active': True, 'last_paid': None})
            dialog.destroy()
            self.show_page('AutoPay')
        flat_button(dialog, 'Create demo mandate  →', save, hover=PURPLE_DARK).pack(pady=5)

    def transaction_row(self, parent, transaction):
        row = tk.Frame(parent, bg=WHITE)
        row.pack(fill='x', pady=8)
        positive = transaction['amount'] >= 0
        tk.Label(row, text='↓' if positive else '↗', bg=MINT if positive else LAVENDER,
                 fg=TEAL if positive else PURPLE, font=(FONT, 15, 'bold'),
                 width=3, height=2).pack(side='left', padx=(0, 13))
        info = tk.Frame(row, bg=WHITE)
        info.pack(side='left', fill='x', expand=True)
        title(info, transaction['name'], 11).pack(anchor='w')
        caption(info, transaction['date'].strftime('%d %b %Y') + '  •  ' + transaction['category'],
                size=9).pack(anchor='w', pady=(4, 0))
        amt = ('+' if positive else '−') + money(transaction['amount'])
        title(row, amt if not self.hide_money else '₹ •••••', 11,
              TEAL if positive else INK).pack(side='right')

    def page_transactions(self):
        self.section_heading(self.page_body, 'All transactions',
                             'Search and filter your simulated transaction history.')
        box, inner = panel(self.page_body, 20)
        box.pack(fill='x')
        tools = tk.Frame(inner, bg=WHITE)
        tools.pack(fill='x', pady=(0, 20))
        search = tk.StringVar()
        search_entry = tk.Entry(tools, textvariable=search, font=(FONT, 11),
                                bg='#F8F9FE', fg=INK, relief='flat',
                                highlightthickness=1, highlightbackground=BORDER)
        search_entry.pack(side='left', fill='x', expand=True, ipady=10, padx=(0, 10))
        search_entry.insert(0, '')
        filter_var = tk.StringVar(value='All transactions')
        dropdown = ttk.Combobox(tools, textvariable=filter_var, state='readonly',
                                values=['All transactions', 'Money in', 'Money out'], width=20)
        dropdown.pack(side='right', ipady=7)
        headings = ('Date', 'Description', 'Category', 'Method', 'Amount', 'Status')
        style = ttk.Style()
        style.configure('Nova.Treeview', rowheight=42, font=(FONT, 10),
                        foreground=INK, background=WHITE, fieldbackground=WHITE, borderwidth=0)
        style.configure('Nova.Treeview.Heading', font=(FONT, 10, 'bold'), padding=10,
                        background='#EFF0FA', foreground=INK)
        style.map('Nova.Treeview', background=[('selected', LAVENDER)],
                  foreground=[('selected', INK)])
        table = ttk.Treeview(inner, columns=headings, show='headings',
                             style='Nova.Treeview', height=12)
        widths = [115, 240, 125, 130, 130, 100]
        for col, width in zip(headings, widths):
            table.heading(col, text=col)
            table.column(col, width=width, stretch=(col == 'Description'), anchor='w')
        sb = ttk.Scrollbar(inner, orient='vertical', command=table.yview)
        table.configure(yscrollcommand=sb.set)
        table.pack(side='left', fill='both', expand=True)
        sb.pack(side='right', fill='y')

        def refresh(*_args):
            for child in table.get_children():
                table.delete(child)
            q = search.get().strip().lower()
            flt = filter_var.get()
            for t in self.transactions:
                if q not in (t['name'] + ' ' + t['category'] + ' ' + t['method']).lower():
                    continue
                if flt == 'Money in' and t['amount'] < 0:
                    continue
                if flt == 'Money out' and t['amount'] >= 0:
                    continue
                amount_text = ('+' if t['amount'] >= 0 else '−') + money(t['amount'])
                if self.hide_money:
                    amount_text = '₹ •••••'
                table.insert('', 'end', values=(t['date'].strftime('%d %b %Y'),
                                               t['name'], t['category'], t['method'],
                                               amount_text, t['status']))
        search.trace_add('write', refresh)
        filter_var.trace_add('write', refresh)
        refresh()

    def page_goals(self):
        self.section_heading(self.page_body, 'Make your goals happen',
                             'Set money aside for the things that matter to you.')
        header, hi = panel(self.page_body, 20)
        header.pack(fill='x', pady=(0, 17))
        caption(hi, 'TOTAL SAVED TOWARD GOALS', size=9).pack(anchor='w')
        title(hi, self.display_amount(sum(g['saved'] for g in self.goals)), 26).pack(anchor='w', pady=(7, 2))
        caption(hi, 'Savings goals are separate demonstration buckets.').pack(anchor='w')
        for goal in self.goals:
            outer, inner = panel(self.page_body, 22)
            outer.pack(fill='x', pady=8)
            head = tk.Frame(inner, bg=WHITE)
            head.pack(fill='x')
            info = tk.Frame(head, bg=WHITE)
            info.pack(side='left')
            title(info, goal['name'], 15).pack(anchor='w')
            caption(info, money(goal['saved']) + ' saved  /  ' + money(goal['target']) + ' target',
                    size=10).pack(anchor='w', pady=(5, 0))
            flat_button(head, '＋ Add savings', lambda g=goal: self.add_to_goal(g),
                        bg=LAVENDER, fg=PURPLE).pack(side='right')
            progress = min(1.0, goal['saved'] / goal['target'])
            tk.Label(inner, text=f'{round(progress * 100)}% complete', bg=WHITE,
                     fg=goal['color'], font=(FONT, 10, 'bold')).pack(anchor='e', pady=(15, 4))
            progress_canvas = tk.Canvas(inner, height=15, bg=WHITE, highlightthickness=0)
            progress_canvas.pack(fill='x')

            def draw(e, widget=progress_canvas, fraction=progress, color=goal['color']):
                widget.delete('all')
                widget.create_rectangle(0, 2, e.width, 13, fill='#EDF0F7', outline='')
                widget.create_rectangle(0, 2, e.width * fraction, 13, fill=color, outline='')
            progress_canvas.bind('<Configure>', draw)

    def add_to_goal(self, goal):
        available = min(self.balance, goal['target'] - goal['saved'])
        if available <= 0:
            messagebox.showinfo('Goal status', 'Goal completed or insufficient available balance.')
            return
        amount = simpledialog.askfloat('Fund your goal',
                                       f"Move demo funds into {goal['name']}:\nMaximum: {money(available)}",
                                       parent=self.root, minvalue=0.01, maxvalue=available)
        if amount is None:
            return
        self.balance -= amount
        goal['saved'] += amount
        self.add_transaction('Saved for ' + goal['name'], 'Savings Goal', -amount, 'Bank Account')
        messagebox.showinfo('Demo savings', f'{money(amount)} allocated to your goal.')
        self.show_page('Savings Goals')

    def page_insights(self):
        self.section_heading(self.page_body, 'Spending insights',
                             'A visual overview of example spending trends and transaction categories.')
        outer, inner = panel(self.page_body, 25)
        outer.pack(fill='x', pady=(0, 17))
        title(inner, 'Spending trend — last 6 months', 15).pack(anchor='w')
        caption(inner, 'Illustrative values for UI demonstration, not real historical data.', size=9).pack(anchor='w', pady=(4, 14))
        chart = tk.Canvas(inner, height=255, bg=WHITE, highlightthickness=0)
        chart.pack(fill='x')
        values = [21000, 17500, 28600, 24300, 34400, 26300]
        months = ['JUN', 'JUL', 'AUG', 'SEP', 'OCT', 'NOV']

        def draw(e):
            chart.delete('all')
            w, h = e.width, 255
            margin_l, margin_r = 52, 25
            top, base = 18, 207
            max_val = 40000
            for v in [0, 10000, 20000, 30000, 40000]:
                y = base - (v / max_val) * (base - top)
                chart.create_line(margin_l, y, w - margin_r, y, fill='#EBEDF5')
                chart.create_text(margin_l - 10, y, text=f'{int(v / 1000)}k',
                                  fill=MUTED, font=(FONT, 9), anchor='e')
            span = (w - margin_l - margin_r) / len(values)
            for i, val in enumerate(values):
                x = margin_l + (i + .5) * span
                bw = min(42, span * .48)
                y = base - (val / max_val) * (base - top)
                chart.create_rectangle(x - bw / 2, y, x + bw / 2, base,
                                       fill=PURPLE if i == len(values) - 1 else '#B8B5FA', outline='')
                chart.create_text(x, y - 11, text=f'{int(val / 1000)}k', fill=INK,
                                  font=(FONT, 9, 'bold'))
                chart.create_text(x, base + 18, text=months[i], fill=MUTED, font=(FONT, 9))
        chart.bind('<Configure>', draw)

        lower, li = panel(self.page_body, 21)
        lower.pack(fill='x')
        title(li, 'Transaction mix — current demo data', 15).pack(anchor='w', pady=(0, 13))
        expenses = {}
        for t in self.transactions:
            if t['amount'] < 0:
                expenses[t['category']] = expenses.get(t['category'], 0) - t['amount']
        if not expenses:
            caption(li, 'No spending recorded yet.').pack(anchor='w')
        for name, value in sorted(expenses.items(), key=lambda item: -item[1])[:7]:
            line = tk.Frame(li, bg=WHITE)
            line.pack(fill='x', pady=7)
            caption(line, name, size=10).pack(side='left')
            title(line, money(value) if not self.hide_money else '₹ •••••', 10).pack(side='right')
            tk.Frame(li, height=1, bg=BORDER).pack(fill='x')

    def page_settings(self):
        self.section_heading(self.page_body, 'Your profile & preferences',
                             'Personalize the demonstration dashboard and review account information.')
        profile, pi = panel(self.page_body, 24)
        profile.pack(fill='x', pady=(0, 17))
        title(pi, 'Account profile', 15).pack(anchor='w', pady=(0, 13))
        for name, value in [('Customer', 'Alex Morgan'), ('Account number', 'XXXX XXXX 4021'),
                            ('Account type', 'Premium Savings (demo)'),
                            ('Branch', 'Bengaluru Central (fictional)'),
                            ('IFSC', 'NOVA0001234 (fictional)'),
                            ('KYC status', 'Verified (demo)')]:
            self.info_pair(pi, name, value, stacked=False)
            tk.Frame(pi, height=1, bg=BORDER).pack(fill='x', pady=5)
        settings, si = panel(self.page_body, 24)
        settings.pack(fill='x')
        title(si, 'App preferences', 15).pack(anchor='w', pady=(0, 13))
        self.toggle_item(si, 'Hide money amounts', 'Mask balances and amounts on screen',
                         self.hide_money, self.flip_hide_money)
        self.toggle_item(si, 'App notifications', 'Enable sample notification messages',
                         self.notifications, self.flip_notifications)
        flat_button(si, 'Sign out  →', self.login_screen, bg=PALE_RED, fg=RED,
                    padx=24, pady=12).pack(anchor='w', pady=(8, 0))

    def flip_hide_money(self):
        self.hide_money = not self.hide_money
        self.show_page('Settings')

    def flip_notifications(self):
        self.notifications = not self.notifications
        self.show_page('Settings')


def main():
    root = tk.Tk()
    NovaBankApp(root)
    root.mainloop()


if __name__ == '__main__':
    main()
