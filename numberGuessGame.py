import random;

tebakanKom = random.randint(1,3);
i = 0;
penanda = False;

while True:
    for i in range(4):
        user_input = int(input("Masukkan Angka : "))

        if user_input < tebakanKom:
            print("Lebih Besar")
        elif user_input>tebakanKom:
            print("Lebih Kecil")
        else :
         if  user_input == tebakanKom:
            print(f"Waw, tebakan anda benar di tebakan ke {i}")
            penanda = True;
            break;
    else:
        print("Yah, anda kehabisan kesempatan")
        break;
    
    if penanda == True:
       break