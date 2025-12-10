import argparse
import pandas as pd

from data_processor import (
    load_csv,
    add_amplitude,
    filter_by_amplitude,
    sort_by_amplitude
)
from visualiser import plot_mean_amplitude


def parse_arguments():
    parser = argparse.ArgumentParser(
        description="Анализ аудиофайлов: амплитуда, фильтрация, сортировка, график."
    )
    parser.add_argument("input_csv", help="Путь к входному CSV-файлу")
    parser.add_argument("output_plot", help="Путь для сохранения графика")
    parser.add_argument("output_csv", help="Путь для сохранения выходного CSV")
    parser.add_argument("limit", type=float, help="Порог фильтрации")
    return parser.parse_args()


def main():
    args = parse_arguments()

    df = load_csv(args.input_csv)
    df = add_amplitude(df)
    filtered_df = filter_by_amplitude(df, args.limit)

    if filtered_df.empty:
        print(f"Нет записей с амплитудой > {args.limit}")
        return

    sorted_df = sort_by_amplitude(filtered_df)

    sorted_df.to_csv(args.output_csv, index=False)

    plot_mean_amplitude(sorted_df, args.output_plot)


if __name__ == "__main__":
    main()