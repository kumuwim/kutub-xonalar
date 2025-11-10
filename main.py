

# 50 masala
# 1 masala
def sonni_yigindisi ():
    son1=int(input("birinchi sonni kiriting:  "))
    son2=int(input("ikkinchi sonni kiriting:  "))
    son3=int(input("uchinchi sonni kiriting:  "))
    yigindi=son1+son2+son3
    return yigindi
natija=sonni_yigindisi()
print(natija)

#2 masala
def matn_harf (matn):
    return matn.upper()
natija=matn_harf("salom mubina lashara")
print(natija)

#3 masala
def kvadrat (son):
    return son**2
natija=kvadrat(70)
print(natija)

# 4 masala
def salom (ism):
    return f"Salom {ism}!"
natija=salom("mubina")

print(natija)

#5 masala
def ortacha_qiymat(a:int, b:int,) ->float:
    return (a+b)/2
natija=ortacha_qiymat(70,75)
print(natija)

#6 masala
def eng_katta_son(sonlar):
    eng_katta=sonlar[0]
    for son in sonlar:
        if son>eng_katta:
            eng_katta=son
            return eng_katta
        
        raqamlar=[1,23,45,67,48,79,25,78,68,1,2,3,4,5,6,7,8,65]
        natija=eng_katta_son(raqamlar)
        print(natija)

# 7 masala
def matn_uzunligi(matn):
     return len(matn)     
natija=matn_uzunligi("mubina lashara") 
print(natija)

#8 masala
def kopaytma (*args):
    natija=1
    for son in args:
        natija*=son
        return natija 
print(kopaytma(2, 3, 4))     
print(kopaytma(5, 10))       
print(kopaytma(1, 2, 3, 4))

# 9 masala
def shaxs_nomlari(**kwargs):
    for key in  kwargs.keys():
        print(kwargs[key],end="")
shaxs_nomlari(isim="mubina",familya="najmiddinova",yosh=12)        


#10 masala
def juft_toq_sonlar(son):
    for i in son:
        if i%2==0:
            return "bu juft son"
        else:
            return "bu toq son"
        
#11 chumadm 
def eng_kichik(list1):
    kichik=list1[0]
    for son in list1:
        if kichik>=son:
            kichik=son
            return kichik
        lst=[3,5,7,86,98,23,87]
        print(eng_kichik(lst))

#12 masala
def sozlar_soni(matn):
    sozlar=matn.split()
    return len(sozlar)
natija=sozlar_soni("mubina gaday lahara yana nmadrla")
print(natija)

#13 masala
def string(*args):
    matn=""
    for i in args:
        matn=matn+i
        return matn
    matn="mubina jinni"
    print(string(matn))


#14 masala
def talbalar_fanlari(**kwargs):
    pass
#15 masala
def ortacha(sonlar):
    jami=0
    for son in sonlar:
        jami+=son
        return jami/len(sonlar)
raqamlar = [2, 4, 6, 8, 10]
print(ortacha(raqamlar))

#16 masala
def faktoral(son):
    natija=1
    for i in range(1,son+1):
        natija*=i
    return natija
print(faktoral(5))

#17 masala
def matn_teskari(matn):
    return matn[::-1]
print(matn_teskari("mubina"))


#18 masala

#19 masala
def keys_kwargs(**kwargs):
    return list(kwargs.keys())
print(keys_kwargs(a=1,b=2,c=3))

#20 masala

#21 masala
def juft_sonlar(son):
    list2=[]
    for i in son:
        if i%2==0:
            list2.append(i)
            return list2
    print(juft_sonlar(1, 2, 3, 4, 5, 6)) 

#22 masala

#23 masala
def summa(**kwargs):
    jami=0
    for i in kwargs:
        jami += kwargs[i]   
        return jami
    print(summa(olma=5000, banan=8000, uzum=7000)) 

#24 masala
# 
# 25 masala
def tashqi_def(son):
    def ichki(x):
        return x*2
    return ichki(son)

#26 masala
def tashqi_funksya(matn):
    def ichki_funksya(soz):
        return soz.upper()
    return ichki_funksya(matn)
print(tashqi_funksya("salom dunyo"))

#27 masala
def ortacha_qiymat(*args):
    if args:
        jami=0
        for son in args:
            jami+=son
            return jami/len(args)
        print(ortacha_qiymat(2, 4, 6, 8))

#28 masala
def musbat_son(sonlar):
    musbatlar=[]
    for i in sonlar:
        if i>0:
             musbatlar.append(i)
             return musbatlar
print(musbat_son(-5, 3, 0, 8, -2, 7))

#29 masala
def unli_harf(matn):
     unli="aeiou"
     nimadr=0
     for harf in matn:
         if harf in unli:
             nimadr+=1
             return nimadr
         print(unli_harf("salom mubina lashara"))

#30 masala

#31 masala
def prime_number(son:int)->str:
    if son<2:
        return f'Tub son emas'
    else:
        for boluvchi in range(2,son,1):
            if son%boluvchi==0:
                return f'Tub son emas'
            else:
                continue
        else:
            return f'Tub son'
        
print(prime_number(15))
print(prime_number(13))
print(prime_number(11))
print(prime_number(14))
print(prime_number(2))

#32 masala
def tartiblangan_royxat(*args):
    return sorted(args)
print(tartiblangan_royxat(5, 2, 9, 1, 7)) 
#33 masala
def tashqi_funksya(matn):
    def ichki_funksya(soz):
        return soz.split()
    return ichki_funksya(matn)
print(tashqi_funksya("mubina nimadr,lalalal nanannana"))

#34 masala





#35 masala
def ro_yxatni_string_qilish(royxat):
    return ', '.join(map(str, royxat))

#36 masala
def eng_kop(matn):
    return matn.caunt("mubina")
print(eng_kop("mubina jinni,mubina lashara,mubina nimadr" ))

#37 masala


#38 masala
def tashqi_funksiyala(son):
        for boluvchi in range(2,son,1):
            if son%boluvchi==0:
                return
  
            


    












         



                    




            


    




   





   






