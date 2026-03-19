def poisk(spisok, chislo):
    spisok.sort()

    left = 0
    right = len(spisok) - 1
    shag = 0

    while left <= right:
        shag += 1
        mid = (left + right) // 2
        tekushee = spisok[mid]

        if tekushee == chislo:
            print(f"{tekushee} - ваше число, нашли за {shag} итерации")
            return

        if tekushee > chislo:
            print(f"{tekushee} - больше")
            right = mid - 1
        else:
            print(f"{tekushee} - меньше")
            left = mid + 1

    print("Число не найдено")

spisok = [1, 5, 10, 100, 126, 300, 600, 1222, 826] 
poisk(spisok, 10)
