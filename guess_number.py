#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
猜数字小游戏
游戏规则：计算机会随机生成一个1-100之间的数字，你需要猜出这个数字是多少。
每次猜测后，计算机会提示你猜的数字是太大还是太小。
"""

import random

def guess_number_game():
    # 生成一个1到100之间的随机数
    secret_number = random.randint(1, 100)
    attempts = 0
    
    print("=" * 50)
    print("🎮 欢迎来到猜数字游戏！")
    print("=" * 50)
    print("我已经想好了一个1到100之间的数字。")
    print("你能猜出它是多少吗？")
    print("输入 'q' 可以随时退出游戏")
    print("=" * 50)
    
    while True:
        try:
            # 获取用户输入
            user_input = input("\n请输入你的猜测 (1-100): ")
            
            # 检查是否要退出
            if user_input.lower() == 'q':
                print(f"\n游戏结束！正确的数字是 {secret_number}")
                print("下次再来玩吧！👋")
                break
            
            # 转换为整数
            guess = int(user_input)
            
            # 验证输入范围
            if guess < 1 or guess > 100:
                print("⚠️  请输入1到100之间的数字！")
                continue
            
            attempts += 1
            
            # 判断猜测结果
            if guess < secret_number:
                print("📈 太小了！再试一次。")
            elif guess > secret_number:
                print("📉 太大了！再试一次。")
            else:
                print("\n" + "=" * 50)
                print(f"🎉 恭喜你，猜对了！答案就是 {secret_number}！")
                print(f"你总共用了 {attempts} 次猜对。")
                
                # 根据尝试次数给出评价
                if attempts <= 5:
                    print("⭐ 太厉害了！你是猜数字大师！")
                elif attempts <= 10:
                    print("👍 很不错！表现优秀！")
                else:
                    print("💪 继续努力！下次会更好！")
                print("=" * 50)
                break
                
        except ValueError:
            print("⚠️  请输入有效的数字或 'q' 退出！")

if __name__ == "__main__":
    guess_number_game()
