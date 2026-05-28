import streamlit as st
import random
import matplotlib.pyplot as plt

st.title("도박 기대값 시뮬레이션")

st.write("버튼을 눌러 100명의 게임 결과를 확인해보세요.")

# 버튼
if st.button("시뮬레이션 시작"):

    people = 100
    games = 1000

    all_histories = []

    plt.figure(figsize=(10,6))

    # 100명 시뮬레이션
    for p in range(people):

        money = 0
        money_history = [0]

        for g in range(games):

            if random.random() < 0.5:
                money += 800
            else:
                money -= 1000

            money_history.append(money)

        all_histories.append(money_history)

        plt.plot(money_history, alpha=0.25)

    # 평균 계산
    average_history = []

    for i in range(games + 1):

        total = 0

        for person in all_histories:
            total += person[i]

        average = total / people
        average_history.append(average)

    # 평균선
    plt.plot(average_history, linewidth=4, label="Average")

    plt.axhline(0)

    plt.xlabel("게임 횟수")
    plt.ylabel("누적 손익")

    plt.title("100명의 게임 결과")

    plt.legend()

    st.pyplot(plt)
