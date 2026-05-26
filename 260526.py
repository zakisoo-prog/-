##dic = {'newjeans':'hypeboy','c언어':'기본언어'}
##dic['이샘'] = '전문학원'
##dic['코딩'] = '뿌듯해'

##print('딕셔너리 키값들 출력:',dic.keys())
##print('딕셔너리 벨류값 출력:',dic.values())
##print('딕셔너리 키, 벨류 동시 출력 :',dic.items())
##print('='*60)
##
##print('기본출력:', dic['c언어'], dic['이샘'], dic['코딩'])

##hypeboy = '이샘'
##if hypeboy in dic.keys():
##    print('키값이 존재합니다.')
##
##newjeans = '뉴진스'
##if newjeans in dic.keys():
##    print(newjeans,'가 존재합니다.')
##else:
##    print(newjeans,'가 키값으로 존재하지 않습니다.')
##    print('{0}가 존재하지 않습니다.'.format(newjeans))
##    print(f'{newjeans}가 존재하지 않습니다.')
    

##print('keys','='*60)
##for key in dic.keys():
##    print(key)
##    
##print('values','='*60)
##for value in dic.values():
##    print(value)
##
##print('items','='*60)
##for key,value in dic.items():
##    print(key,value)


##scores = {'국어': 80, '수학': 92, '영어' : 87}
##
##
##print('국어 :', scores['국어'])
##print('수학 :', scores['수학'])
##print('영어 :', scores['영어'])                    
##print('총점 :',sum(scores.values()))
##print("평균:{:.2f}".format(sum(scores.values())/3))



##game_character = {"name":"AAA","1v":10,"hp":50,"equip":["sword","shield","potion","map"]}
##
##
##
####print(game_character)
####del game_character["1v"]
####print(game_character)
####
####del game_character["equip"][1]
####print(game_character)
####
####del game_character["equip"]
####print(game_character)
##
##temp = game_character.pop("name")
##print(temp)
##print(game_character)
##
##del game_character
##print(game_character)



##
##potions = {"red":"초보자용 HP 포션", "blue":"초보자용 MP 포션", "yellow": "초보자용 SP 포션", "purple": "고급 HP/MP 포션"}
##
##for name, description in list(potions.items()):
##    if "초보자용" in description:
##        del potions[name]
##
##print(potions)



##followers = { "강민수": True, "이철수":False, "오민지": True, "박수민":False}
##
##print("이전 팔로워 :"," ".join(followers.keys()))
##
##for name, description in list(followers.items()):
##    if False == description:
##        del followers[name]
##print("현재 팔로워 : "," ".join(followers.keys()))



##dic = {}
##dic['name'] = '코딩이'
##dic['score'] = {'국어':90, '영어':82, '수학':71}
##dic['address'] = '천안시 불당동'
##
##print(f'학생이름 : {dic["name"]}')
##print(f'학생성적 => \
##국어 {dic["score"]["국어"]}점\
##수학 {dic["score"]["수학"]}점\
##영어 {dic["score"]["영어"]}점')
##
##
##print(f'총점은 : {sum(dic["score"].values())}\
##평균은 : {sum(dic["score"].values())/3:.2f}')
##
##print(f'주소는 : {dic["address"]}')
##
##
##print('for문으로 변경한다면 ')
##print('학생성적 =>', end = ' ')
##for k,v in dic['score'].items():
##    print(f'{k} {v}점',end=' ')
##print()
##total =  sum(dic['score'].values())
##avg = total / len(dic['score'].values())
##
##print(f'총점은 : {total}평균은 : {avg}')




























