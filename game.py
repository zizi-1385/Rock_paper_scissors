import random  # کتابخانه رندوم رو وارد می‌کنیم تا کامپیوتر بتونه انتخاب تصادفی کنه

while True:  # یک حلقه بی‌نهایت برای اینکه بازی تا وقتی کاربر بخواد ادامه داشته باشه
    # از کاربر می‌خوایم انتخابش رو بزنه (R یا P یا S)
    player_choice = input("Rock[R], paper[P], scissors[S]? ").lower()
    
    # لیست انتخاب‌های ممکن برای کامپیوتر
    lst = ['rock', 'paper', 'scissors']
    
    # کامپیوتر به صورت تصادفی یکی از موارد لیست رو انتخاب می‌کنه
    computer_choice = random.choice(lst)
    
    # نمایش انتخاب بازیکن و کامپیوتر روی صفحه
    print(f"\nplayer chose {player_choice}, computer chose {computer_choice}.\n")

    #ورودی کاربر با کامپیوتر یکسان بودهم برای حالتی که کاربر مخفف وارد کنه هم حالتی که کابر کلمروکامل وارد کنه
    if player_choice == computer_choice or player_choice==computer_choice[0]:
        print("choice to ba computer yeksan bod! Try Again!")
        
    #  بررسی انتخاب سنگ (  R یا r  )
    elif player_choice == "R" or player_choice == "r"or player_choice=='rock':
        if computer_choice == "scissors": # اگر کامپیوتر قیچی زده باشه، کاربر برنده میشه
            print("Rock smashes scissors! you WIN!")
        else: # در غیر این صورت (کامپیوتر کاغذ زده) کاربر می‌بازه
            print("you LOSE!")
            
    # بررسی انتخاب کاغذ ( P یا p )
    elif player_choice == "P" or player_choice == "p"or player_choice=='paper':
        if computer_choice == "rock": # اگر کامپیوتر سنگ زده باشه، کاربر برنده میشه
            print("Paper smashes rock! you WIN!")
        else: # در غیر این صورت (کامپیوتر قیچی زده) کاربر می‌بازه
            print("you LOSE!")
            
    #  بررسی انتخاب قیچی ( S یا s)
    elif player_choice == "S" or player_choice == "s"or player_choice=='scessors':
        if computer_choice == "paper": # اگر کامپیوتر کاغذ زده باشه، کاربر برنده میشه
            print("Scissors smashes paper! you WIN!")
        else: # در غیر این صورت (کامپیوتر سنگ زده) کاربر می‌بازه
            print("you LOSE!")

    #  پرسیدن از کاربر که آیا می‌خواد دوباره بازی کنه یا نه
    play_again = input("play again? (y/n): ")
    
    #اگرyرو انتخاب کرد بازی دوباره از اول شروع بشه
    if play_again.lower() != 'y':
        break
