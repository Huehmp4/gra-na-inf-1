import random
gracz = [5, 100, 50, 0, 0, 100]
goblin_1 = [2, 30]
goblin_2 = [5,50]
goblin_boss = [20, 230]
while gracz[1] > 0:
    print("możliwe akcje: 1 - iść do lasu, 2 - iść do miasta, 3 - statystyki 4 - szpital")
    inp = int(input())

    if inp == 3:
        print(f'atak - {gracz[0]}, zdrowie - {gracz[1]}, mana - {gracz[2]} kasa - {gracz[3]} rzeczy do sprzedania {gracz[4]}')
        if gracz[3] == 0:
            print('Ha! biedak')
    elif inp == 213769:
        print('cheat code activated')
        gracz[0] = 96478268476237842
        gracz[1] = 96478268476237842
        gracz[3] = 96478268476237842
        gracz[5] = 96478268476237842

    elif inp == 2:
        print('poszedłeś do miasta, gdzie dalej? 1 - sprzedawca broni i innych rzeczy 2 - kupiec 3 - ide jednak do lasu')
        miasto = int(input())
        if miasto == 1:
            print('poszedłeś do sprzedawcy broni i innych rzeczy, co robisz ? 1 - chce kupić broń 2 - chce kupić zbroje 3 - ide jednak do miasta')
            sprzedawca = int(input())
            if sprzedawca == 1:
                print('jaki miecz stary? 1 - chiński 10 ataku za 5 zł 2 - jakiś pierwszy lepszy na ulicy znaleziony 15 ataku za 10 zł')
                print('3 - europejski majstersztyk 30 ataku za 30 zł 4 - polski majstersztyk - 40 ataku 45 zł 5 mieczysław 100 ataku 350 zł')
                sklep = int(input())
                if sklep == 1:
                    if gracz[3] < 5:
                        print('sklepikarz wywala cie z sklepu wkurzony bo chciałeś kupić coś chociarz, że ni masz kasy')
                    else:
                        gracz[3] -= 5
                        gracz[0] += 10
                        print('kupiłeś miecz chiński... czujesz tą biedotę w rękach')
                elif sklep == 2:
                    if gracz[3] < 10:
                        print('sklepikarz wywala cie z sklepu wkurzony bo chciałeś kupić coś chociarz, że ni masz kasy')
                    else:
                        gracz[3] -= 10
                        gracz[0] += 15
                        print('kupiłeś pierwszy lepszy na ulicy znaleziony miecz... czujesz, że był już używany')
                elif sklep == 3:
                    if gracz[3] < 30:
                        print('sklepikarz wywala cie z sklepu wkurzony bo chciałeś kupić coś chociarz, że ni masz kasy')
                    else:
                        gracz[3] -= 30
                        gracz[0] += 30
                        print('kupiłeś europejski majstersztyk ... czujesz, że to perfekcja, ale wiesz, że są lepsze miecze')
                elif sklep == 4:
                    if gracz[3] < 45:
                        print('sklepikarz wywala cie z sklepu wkurzony bo chciałeś kupić coś chociarz, że ni masz kasy')
                    else:
                        gracz[3] -= 45
                        gracz[0] += 40
                        print('kupiłeś polski majstersztyk... masz to samo uczucie jak przy zakupie europejskiego majstersztyku')
                elif sklep == 5:
                    if gracz[3] < 350:
                        print('sklepikarz wywala cie z sklepu wkurzony bo chciałeś kupić coś chociarz, że ni masz kasy')
                    else:
                        gracz[3] -= 350
                        gracz[0] += 100
                        print('kupiłeś mieczysław... czujesz, że nie ma lepszego miecza i, że ten miecz był wykonany z najwyszszej jakości materiałów')
            elif sprzedawca == 2:
                print('jaka zbroja stary? 1 - zbroja z puszek po groszku + 10 hp za 7 zł 2 - zbroja z amazon prume + 15 hp za 12 zł 3 -zbroja z chińskiej stali + 20 hp za 22 zł')
                print('4 - zbroja legendarnego bożydara + 45 hp za 50 zł 5 zbroisław + 150 hp za 450 zł')
                sklep_1 = int(input())
                if sklep_1 == 1:
                    if gracz[3] < 7:
                        print('sklepikarz wywala cie z sklepu wkurzony bo chciałeś kupić coś chociarz, że ni masz kasy')
                    else:
                        gracz[3] -= 7
                        gracz[1] += 10
                        gracz[5] += 10
                        print('kupiłeś zbroję z puszek po groszku... czujesz tą biedotę w na sobie')
                elif sklep_1 == 2:
                    if gracz[3] < 12:
                        print('sklepikarz wywala cie z sklepu wkurzony bo chciałeś kupić coś chociarz, że ni masz kasy')
                    else:
                        gracz[3] -= 10
                        gracz[1] += 15
                        gracz[5] += 15
                        print('kupiłeś pierwszy lepszy na ulicy znaleziony miecz... czujesz, że był już używany')
                elif sklep_1 == 3:
                    if gracz[3] < 22:
                        print('sklepikarz wywala cie z sklepu wkurzony bo chciałeś kupić coś chociarz, że ni masz kasy')
                    else:
                        gracz[3] -= 22
                        gracz[1] += 20
                        gracz[5] += 20
                        print('kupiłeś zbroję z chinskiej stali... cieszysz się bo małe chinskie rączki dobrze to stworzyły')
                elif sklep_1 == 4:
                    if gracz[3] < 50:
                        print('sklepikarz wywala cie z sklepu wkurzony bo chciałeś kupić coś chociarz, że ni masz kasy')
                    else:
                        gracz[3] -= 50
                        gracz[1] += 45
                        gracz[5] += 45
                        print('kupiłeś zbroję legendarnego bożydara... ty kochasz bożydara... każdy w tym mieście kocha bożydara')
                elif sklep_1 == 5:
                    if gracz[3] < 450:
                        print('sklepikarz wywala cie z sklepu wkurzony bo chciałeś kupić coś chociarz, że ni masz kasy')
                    else:
                        gracz[3] -= 450
                        gracz[1] += 150
                        gracz[5] += 150
                        print('kupiłeś zbroisława... w tej zbroii czujesz się bosko')
            elif sprzedawca == 3:
                continue 
        elif miasto == 2:
            print('poszedłeś do kupca, co robisz? 1 - sprzedaje 2 - jednak wracam do miasta')
            kupiec = int(input())
            if kupiec == 1:
                if gracz[4] == 0:
                    print('powietrza od ciebie kupiec nie chce')
                elif gracz[4] > 0:
                    print('kupiec to kupuje')
                    gracz[3] += 10
                    print(f'tyle teraz masz kasy {gracz[3]}')
    elif inp == 4:
        print('poszedłeś do szpitala, mogą cię uleczyć do max hp za 5 zł')

        if gracz[1] >= 100:
            print('masz max hp, ni widzą sensu w leczeniu cie')

        elif gracz[3] < 5:
            print('jakim cudem ty ni masz kasy na to XDDDD')

        else:
            gracz[1] = gracz[5]
            gracz[3] -= 5
            print('uleczono ciebie, teraz masz max  hp')
    elif inp == 1:
        print('idziesz do lasu, co robisz? 1 - idiesz se gdzies 2 - idziesz spowrotem do miasta')
        las = int(input())
        rand = random.randint(1,10)
        if las == 1:
            if rand < 8:
                print('idziesz lasem i spotykasz...')
                rand_2 = int(random.randint(1,10))
                if rand_2 == 1 or rand_2 == 2 or rand_2 == 3 or rand_2 == 4 or rand_2 == 5:
                    print('spotykasz słabego goblina ma 2 ataku i 30 hp, dostał byś w nagrodę 10 zł, co robisz? 1 - walczysz 2 - uciekasz')
                    walka = int(input())
                    if walka == 1:
                        while goblin_1[1] > 0:
                            gracz[1] -= goblin_1[0]
                            if gracz[1] <= 0:
                                print('umierasz od słabego goblina XDDDDD')
                                break
                            goblin_1[1] -= gracz[0]
                        if gracz[1] > 0:
                                gracz[3] += 10
                                print(f'pokonałeś słabego goblina dostajesz 10 zł masz teraz {gracz[3]}')
                    if walka == 2:
                        continue
                elif rand_2 == 6 or rand_2 == 7 or rand_2 == 8 or rand_2 == 9:
                    print('spotykasz średniego goblina ma 5 ataku i 50 hp, w nagrodę byś dostał 30 zł, co robisz? 1 - walka 2 - uciekasz')
                    walka_2 = int(input())
                    if walka_2 == 1:
                        while goblin_2[1] > 0:
                            gracz[1] -= goblin_2[0]
                            if gracz[1] <= 0:
                                print('zabił cie średni goblin')
                                break
                            goblin_2[1] -= gracz[0]
                        if gracz[1] > 0:
                                gracz[3] += 30
                                print(f'dostałeś 30 zł, masz teraz {gracz[3]}')
                    elif walka_2 == 2:
                        continue
                elif rand_2 == 10:
                    print('spotykasz dużego goblina (bossa) ma on 20 ataku i 230 hp, w nagrode byś dostał 150 zł, co robisz? 1 - walka 2 - uciekasz')
                    walka_4 = int(input())
                    if walka_4 == 1:
                        while goblin_boss[1] > 0:
                            gracz[1] -= goblin_boss[0]
                            if gracz[1] <= 0:
                                print('zabił cie duży goblin')
                                break
                            goblin_boss[1] -= gracz[0]
                        if gracz[1] > 0:
                                gracz[3] += 150
                                print(f'dostałeś 150 zł, masz teraz {gracz[3]}')
                    elif walka_4 == 2:
                        continue
            elif rand > 8:
                print('znajdujesz rzecz')
                gracz[4] += 1
        if las == 2:
            continue