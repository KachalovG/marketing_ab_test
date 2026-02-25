import pandas as pd
import numpy as np
from scipy.stats import norm


def load_data(file_path: str) -> pd.DataFrame:
    return pd.read_csv(file_path,sep=',')


def compute_proportions(df: pd.DataFrame):
    n1 = df.loc[0, "n_users"]
    m1 = df.loc[0, "n_converted"]

    n2 = df.loc[1, "n_users"]
    m2 = df.loc[1, "n_converted"]

    p1 = m1 / n1
    p2 = m2 / n2

    return n1, m1, p1, n2, m2, p2


def z_test_proportions(n1, m1, n2, m2):
    p1 = m1 / n1
    p2 = m2 / n2

    # объединённая оценка
    p_pool = (m1 + m2) / (n1 + n2)

    # стандартная ошибка при H0
    se = np.sqrt(p_pool * (1 - p_pool) * (1/n1 + 1/n2))

    z = (p1 - p2) / se

    p_value = 2 * (1 - norm.cdf(abs(z)))

    return z, p_value


def confidence_interval(n1, m1, n2, m2, alpha=0.05):
    p1 = m1 / n1
    p2 = m2 / n2
    diff = p1 - p2

    # стандартная ошибка для ДИ
    se = np.sqrt(
        p1 * (1 - p1) / n1 +
        p2 * (1 - p2) / n2
    )

    z_crit = norm.ppf(1 - alpha / 2)

    lower = diff - z_crit * se
    upper = diff + z_crit * se

    return diff, lower, upper


def main():
    df = load_data("../data/marketing_ab_test_z_table.csv")
    print(df.columns)
    n1, m1, p1, n2, m2, p2 = compute_proportions(df)

    print("=== Исходные данные ===")
    print(f"Group 1: n={n1}, converted={m1}, p1={p1:.6f}")
    print(f"Group 2: n={n2}, converted={m2}, p2={p2:.6f}")

    z, p_value = z_test_proportions(n1, m1, n2, m2)

    print("\n=== Z-тест ===")
    print(f"z = {z:.4f}")
    print(f"p-value = {p_value:.20f}")

    diff, lower, upper = confidence_interval(n1, m1, n2, m2)
    print("H0: средняя конверсия ad равняется средней конверсии psa")
    print("\n=== 95% Доверительный интервал для разности долей ===")
    print(f"95% ДИ: [{lower:.6f}, {upper:.6f}]")

    if p_value < 0.05:
        print("\nВывод: различие статистически значимо.")
    else:
        print("\nВывод: статистически значимого различия нет.")


if __name__ == "__main__":
    main()