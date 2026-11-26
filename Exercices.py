# while True:
#     user = int(input("Enter your number: "))
#     user1 = user % 2
#     if user1 == 0:
#         print(f"The number you entered is pair:{user1} ")
#     else:
#         print(f"The number you entered is impair: {user1}")


# user = int(input("Enter duration you want 'should be in seconds': "))
# user_hours = user // 3600
# user_minutes = user_hours // 60
# user_seconds = user
# print(f"The duration in hours: {user_hours}:{user_minutes}:{user_seconds}")


# user = input("Enter three intiger numbers 'e.g: 3 6 9' ")
# user1 = [int(x)  for x in user.split()]
# for i in range(len(user1)):
#     for j in range(0, len(user1) -i -1):
#         if user1[j] < user1[j+1]:
#             user1[j], user1[j+1] = user1[j+1], user1[j]
# print(user1)



# a = int(input("Enter the first number: "))
# b = int(input("Enter the second number: "))
# c = int(input("Enter the therd number: "))
# if a == b == c :
#     print("The numbers are equals")
# if a > b and a > c :
#     print(f"The bigger number is: {a}")
# if b > a and b > c :
#     print(f"The bigger number is: {b}")
# if c > a and c > b :
#     print(f"The bigger number is: {c}")

# montant = int(input("saisir le montant de ton achats: "))
# def taux_reduction(m,taux):
#     return (m//100) * taux

# if 1000 <= montant <= 2999:
#     m_reduction = taux_reduction(montant,5)
#     reduction = montant - m_reduction
#     print(f"Reduction jusqu'a 5% = {reduction} DH")
# elif 3000 <= montant <= 4999 :
#     m_reduction = taux_reduction(montant,10)
#     reduction = montant - m_reduction
#     print(f"Reduction jusqu'a 10% = {reduction} DH")
# elif montant >= 5000 :
#     m_reduction = taux_reduction(montant,15)
#     reduction = montant - m_reduction
#     print(f"Reduction jusqu'a 15% = {reduction} DH")
# else :

#     print(f"Aucune reduction disponible = {montant} DH")

# annee = int(input("Saisir une annee :"))
# bissextile = annee // 400
# if bissextile and int :
#     print("L'annee est bissextile")
# else:
#     print("L'annee n'est pas bissextile")


 
# n = int(input("Saisir un entier positif: "))
# for i in range(n):
#     n = n-1
#     print(n)
# print("Fin du compte a revours !")


x = 15
y = int(input("Enter your number: "))
while True:
    if x > y:
        print("The number is less then the secret number!")
        y = int(input("Enter your number: "))
    if x < y:
        print("The number is bigger then the secret number!")
        y = int(input("Enter your number: "))
    elif x == y:
        print("You find the exact secret number!!")
        break

print("End of the game!")