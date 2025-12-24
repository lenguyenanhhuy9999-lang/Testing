import string as str
print('Dat mat khau cua ban')
n=input()
def kiem_tra_pass(password):
    check_chu_hoa = False
    check_chu_thuong=False
    check_so=False
    check_ky_tu_dac_biet=False
    if len(password) < 8:
        print("Vui long nhap lai dung ky tu")
    else:
        for check in password:
            if check.isupper():
                check_chu_hoa = True
            if check.islower():
                check_chu_thuong=True
            if check.isdigit():
                check_so=True
            if check in str.punctuation:
                check_ky_tu_dac_biet=True
            if check_chu_hoa and check_chu_thuong and check_so and check_ky_tu_dac_biet:
                break
        if check_chu_hoa and check_chu_thuong and check_so and check_ky_tu_dac_biet:
            print("mat khau dat dung")
            return True
        else:
            if not check_chu_hoa: print("Thieu chu cai hoa")
            if not check_chu_thuong: print("thieu chu cai thuong")
            if not check_so: print("Thieu chu so")
            if not check_ky_tu_dac_biet: print("Thieu ky tu dac biet")
            return False
kiem_tra_pass(n)




