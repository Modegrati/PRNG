import random
import time
import os
import sys
from colorama import init, Fore, Back, Style
from pyfiglet import Figlet
from datetime import datetime

init(autoreset=True)

# --- Hollywood Cyber Banner ---
def cyber_banner():
    f = Figlet(font='cyberlarge')
    print(Fore.CYAN + f.renderText("PRNG PREDICTOR"))
    print(Fore.RED + "====================================")
    print(Fore.YELLOW + ">> Hybrid Algorithm Activated")
    print(Fore.GREEN + ">> Input: 5 Numbers, Output: Next Prediction")
    print(Fore.MAGENTA + ">> Mode: CYBER HOLLYWOOD v2.0")
    print(Fore.RED + "====================================\n")

# --- Simulate loading effect ---
def loading_effect(text, duration=1.5):
    for _ in range(int(duration * 10)):
        for frame in ["|", "/", "-", "\\"]:
            sys.stdout.write(f"\r{Fore.CYAN}[{frame}] {text}")
            sys.stdout.flush()
            time.sleep(0.025)
    sys.stdout.write("\r" + " " * 40 + "\r")

# --- LCG for Digit 1 ---
def lcg(seed, a=1664525, c=1013904223, m=2**32):
    return (a * seed + c) % m

# --- XORShift for Digit 2 ---
def xorshift32(state):
    state ^= state << 13
    state ^= state >> 17
    state ^= state << 5
    return state & 0xFFFFFFFF

# --- Mersenne Twister for Digit 3 & 4 ---
def mt_predict(seed):
    random.seed(seed)
    return random.randint(0, 9), random.randint(0, 9)

# --- Analyze last digit pattern ---
def analyze_last_digit_pattern(numbers):
    last_digits = [int(str(n)[-1]) for n in numbers]
    diffs = [last_digits[i+1] - last_digits[i] for i in range(len(last_digits)-1)]
    return last_digits, diffs

# --- Predict next number using hybrid PRNG ---
def predict_next_number(numbers):
    last_num = numbers[-1]
    d1, d2, d3, d4 = map(int, list(str(last_num).zfill(4)))

    seed = int(time.time() * 1000) % 10000

    # Hybrid PRNG logic
    digit1 = lcg(seed + d1) % 10
    digit2 = xorshift32(seed + d2) % 10
    digit3, digit4 = mt_predict(seed + d3 + d4)

    return f"{digit1}{digit2}{digit3}{digit4}"

# --- Main CLI Interface ---
def main():
    os.system('cls' if os.name == 'nt' else 'clear')
    cyber_banner()

    print(Fore.CYAN + "Masukkan 5 angka 4D (pisahkan dengan spasi):")
    input_str = input(Fore.WHITE + ">> ").strip()

    numbers = input_str.split()
    if len(numbers) != 5 or not all(num.isdigit() for num in numbers):
        print(Fore.RED + "Input tidak valid! Harus 5 angka 4D.")
        return

    numbers = list(map(int, numbers))
    print(Fore.GREEN + "\nAngka yang dimasukkan:")
    for num in numbers:
        print(Fore.YELLOW + f"> {num}")

    loading_effect("Menganalisis pola digit terakhir...", 2)

    last_digits, diffs = analyze_last_digit_pattern(numbers)
    print(Fore.CYAN + "\nDigit terakhir dan selisih:")
    for i in range(len(last_digits)):
        if i < len(diffs):
            print(Fore.MAGENTA + f"{last_digits[i]} -> {last_digits[i+1]}  (diff: {diffs[i]})")
        else:
            print(Fore.MAGENTA + f"{last_digits[i]}")

    loading_effect("Mengaktifkan Hybrid PRNG...", 2)

    prediction = predict_next_number(numbers)
    print(Fore.RED + "\n==============================")
    print(Fore.WHITE + Back.GREEN + Style.BRIGHT + f" PREDIKSI ANGKA BERIKUTNYA: {prediction} ")
    print(Fore.RED + "==============================\n")

    print(Fore.CYAN + "Ingin memprediksi lagi? (y/n)")
    choice = input(">> ").strip().lower()
    if choice == 'y':
        main()
    else:
        print(Fore.BLUE + "System shutdown initiated...")
        time.sleep(1)
        print(Fore.RED + "Terima kasih telah menggunakan Cyber PRNG Predictor.")

if __name__ == "__main__":
    main()
