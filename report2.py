#반사관계 확인
def isReflexive(mat):
    for i in range(0,5):
        for j in range(0,5):
            if ((i==j) and (mat[i][j]!=1)):
                return False
    return True

#대칭관계 확인
def isSymmetric(mat):
    for i in range(0,4):
        for j in range(i+1,5):
            if (mat[i][j]!=mat[j][i]):
                return False
    return True

#R^2구하는 함수
def getSquare(mat):
    r2 = []
    for i in range(0,5):
        temp = []
        for j in range(0,5):
            value = 0
            for k in range(0,5):
                value = (value | (mat[i][k] & mat[k][j]))
            temp.append(value)
        r2.append(temp)
    return r2

#추이관계 확인
def isTransitive(mat):
    mat2 = getSquare(mat)
    for i in range(0,5):
        for j in range(0,5):
            if ((mat2[i][j]==1) and (mat[i][j]==0)): #R^2에는 있는게 R에는 없으면 안됨
                return False
    return True

#동치관계 확인
def isEquivalence(mat):
    if (isReflexive(mat) and isSymmetric(mat) and isTransitive(mat)):
        return True
    else:
        return False

#동치관계 출력
def printEquivalence(mat):
    if isReflexive(mat):
        print("반사 관계 입니다")
    else:
        print("반사 관계가 아닙니다")
    if isSymmetric(mat):
        print("대칭 관계 입니다")
    else:
        print("대칭 관계가 아닙니다")
    if isTransitive(mat):
        print("추이 관계 입니다")
    else:
        print("추이 관계가 아닙니다")

    if (isReflexive(mat) and isSymmetric(mat) and isTransitive(mat)):
        print("따라서 동치 관계 입니다")

    else:
        print("따라서 동치 관계가 아닙니다")
    return None


#동치류 구하는 함수
def getEqClass(mat):
    if isEquivalence(mat):
        for i in range(0,5):
            temp = []
            for j in range(0,5):
                if (mat[i][j] == 1):
                    temp.append(j+1)
            print(f"동치류 [{i+1}] = {{", end='')
            if len(temp) == 1:
                print(temp[0], end='')
                print('}', end='')
            else:
                for k in range(len(temp)):
                    if k<len(temp)-1:
                        print(temp[k], end=', ')
                    else:
                        print(f"{temp[k]}}}", end='')
            print()
    return None

#관계행렬을 이용해 관계출력
def printRelation(mat):
    result = '{'
    for i in range(0,5):
        for j in range(0,5):
            if mat[i][j]==1:
                result += '(' + str(i+1) + ',' + str(j+1) + "), "
    result = result.rstrip(", ") + '}'
    print(result)
    return None

#폐포 구하는 함수
def getClosure(mat):
    #동치가 아닐때만 구함
    if not isEquivalence(mat):
        print("=================")
        print("폐포를 구합니다")
        print("\n")
    if not isReflexive(mat):
        rc = [row[:] for row in mat] #복사
        for i in range(0,5):
            for j in range(0,5):
                if i==j:
                    rc[i][i]=1
        print("반사관계")
        print("폐포 변환 전:", end='')
        printRelation(mat)
        print("폐포 변환 후:", end='')
        printRelation(rc)
        print("---------------------")
        print("다시 동치 관계인지 확인합니다")
        printEquivalence(rc)
        getEqClass(rc)
        print("=====================")

    if not isSymmetric(mat):
        sc = [row[:] for row in mat] #복사
        for i in range(0, 4):
            for j in range(i + 1, 5):
                if (sc[i][j] != sc[j][i]):
                    sc[i][j]=1
                    sc[j][i]=1

        print("대칭관계")
        print("폐포 변환 전:", end='')
        printRelation(mat)
        print("폐포 변환 후:", end='')
        printRelation(sc)
        print("---------------------")
        print("다시 동치 관계인지 확인합니다")
        printEquivalence(sc)
        getEqClass(sc)
        print("=====================")

    if not isTransitive(mat):
        tc = [row[:] for row in mat] #복사

        #와샬 알고리즘
        for i in range(0,5):
            for j in range(0,5):
                for k in range(0,5):
                    if tc[j][k] == 0 and tc[j][i] == 1 and tc[i][k] == 1:
                        tc[j][k] = 1

        print("추이관계")
        print("폐포 변환 전:", end='')
        printRelation(mat)
        print("폐포 변환 후:", end='')
        printRelation(tc)
        print("---------------------")
        print("다시 동치 관계인지 확인합니다")
        printEquivalence(tc)
        getEqClass(tc)
        print("=====================")

def isIrreflexive(mat):
    for i in range(0,5):
        for j in range(0,5):
            if i==j:
                if (mat[i][j])!=0:
                    return False
    return True

def isAntisymmetric(mat):
    for i in range(0,4):
        for j in range(i+1,5):
            if (mat[i][j]==1 and mat[j][i]==1):
                return False
    return True



relationMatrix = [] #관계행렬
print("각 행을 공백으로 구분하여 한 줄씩 입력해주세요.")

#관계행렬 입력받음
for i in range(0,5):

    while True:
        row_str = input(f"행 {i + 1}: ").split()

        try:
            row = list(map(int, row_str))
        except ValueError:
            print("숫자만 입력가능합니다 다시 입력해주세요")
            continue

        if all(x in (0, 1) for x in row):
            if (len(row)==5):
                relationMatrix.append(row)
                break
            else:
                print("5개를 입력해야 합니다 다시 입력해주세요")
        else:
            print("0과 1만 입력 가능합니다. 다시 입력해주세요")

printEquivalence(relationMatrix)
getEqClass(relationMatrix)
getClosure(relationMatrix)
print("추가기능: 비반사관계와 반대칭관계의 판별")
if isIrreflexive(relationMatrix):
    print("비반사관계 입니다")
else:
    print("비반사관계가 아닙니다")
if isAntisymmetric(relationMatrix):
    print("반대칭관계 입니다")
else:
    print("빈대칭관계가 아닙니다")