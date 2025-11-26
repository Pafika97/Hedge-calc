
"""
Простой калькулятор хеджа для Dual Investment на ETH/USDT.

Что делает:
- спрашивает параметры сделки Dual Investment:
    * сумма вклада в USDT
    * сколько ETH вы получите, если цена будет <= страйка (цифра с экрана Gate)
    * текущая рыночная цена ETH (с фьючерсов или спота)
    * желаемый коэффициент хеджа (hedge_ratio, 1.0 = ровно, 1.02 = с запасом)
    * плечо фьючерса (по умолчанию 1x)
- считает:
    * размер хеджируемой позиции в ETH
    * нотионал (USDT) под хедж
    * рекомендованный размер шорта в ETH и USDT
    * ориентировочную маржу при заданном плече

Запуск:
    python hedge_calc.py
"""

def ask_float(prompt, default=None):
    while True:
        s = input(prompt).strip()
        if not s and default is not None:
            return float(default)
        try:
            return float(s.replace(",", "."))
        except ValueError:
            print("Введите число (можно с точкой или запятой).")


def main():
    print("=== Калькулятор хеджа Dual Investment (ETH/USDT) ===\n")

    invest_usdt = ask_float("Сумма вклада в Dual Investment (USDT): ")
    payout_eth = ask_float("Сколько ETH вы получите при сценарии <= страйка (с экрана Gate, например 0.01374892): ")
    eth_price = ask_float("Текущая цена ETH (USDT): ")
    hedge_ratio = ask_float("Коэффициент хеджа (1.0 = ровно, 1.02 = с 2% запасом) [по умолчанию 1.0]: ", default=1.0)
    leverage = ask_float("Плечо фьючерса (обычно 1) [по умолчанию 1]: ", default=1.0)

    # Нотионал позиции (стоимость ETH, которую вы получите)
    base_notional = payout_eth * eth_price

    # Хедж с коэффициентом
    hedge_notional = base_notional * hedge_ratio
    hedge_eth = hedge_notional / eth_price

    # Ориентировочная маржа (упрощённо: notional / leverage)
    approx_margin = hedge_notional / leverage

    print("\n=== Результат расчёта ===")
    print(f"Сумма вклада DI:          {invest_usdt:.4f} USDT")
    print(f"ETH при сценарии <= K:    {payout_eth:.8f} ETH")
    print(f"Текущая цена ETH:         {eth_price:.2f} USDT")
    print(f"Базовый нотионал (без запаса): ~{base_notional:.4f} USDT")
    print(f"Коэффициент хеджа:        {hedge_ratio:.4f}")
    print(f"\n→ Хеджировать нужно:")
    print(f"   Примерный нотионал:    ~{hedge_notional:.4f} USDT")
    print(f"   Размер шорта (ETH):    ~{hedge_eth:.8f} ETH")
    print(f"\nЕсли фьючерс ETHUSDT позволяет указывать сумму в USDT:")
    print(f"   Откройте шорт примерно на {hedge_notional:.4f} USDT (1x).")
    print(f"\nЕсли нужно знать ориентировочную маржу при плече {leverage:.2f}x:")
    print(f"   Оценка маржи:          ~{approx_margin:.4f} USDT")
    print("\nВнимание: реальная маржа на Gate.io может немного отличаться (учёт шага цены, правил риска и т.п.),")
    print("но этот калькулятор даёт хорошую оценку размера хеджа по нотионалу.\n")


if __name__ == '__main__':
    main()
