import math
import sys

EXIT_WORDS = ("e", "exit")


def ask(prompt):
    try:
        text = input(prompt).strip()
    except (EOFError, KeyboardInterrupt):
        text = "exit"
    if text.lower() in EXIT_WORDS:
        print("Goodbye!")
        sys.exit()
    return text


def read_count():
    while True:
        try:
            n = int(ask("How many data points? "))
            if n < 2:
                print("You need at least 2 points to fit a line. Try again.")
                continue
            return n
        except ValueError:
            print("Please enter a whole number, like 5. Try again.")


def read_point(i):
    while True:
        text = ask(f"Point {i + 1} (x y): ")
        try:
            x_str, y_str = text.replace(",", " ").split()
            return (float(x_str), float(y_str))
        except ValueError:
            print("Please enter exactly two numbers, like 3 5.9. Try again.")


def read_points():
    n = read_count()
    points = []
    for i in range(n):
        points.append(read_point(i))
    return points


def least_squares(points):
    n = len(points)

    sum_x = sum_y = sum_xy = sum_x2 = sum_y2 = 0.0
    for x, y in points:
        sum_x += x
        sum_y += y
        sum_xy += x * y
        sum_x2 += x * x
        sum_y2 += y * y

    ss_xx = n * sum_x2 - sum_x ** 2
    ss_xy = n * sum_xy - sum_x * sum_y
    ss_yy = n * sum_y2 - sum_y ** 2

    if ss_xx == 0:
        raise ValueError("All x values are the same, so the line is vertical (no slope).")

    m = ss_xy / ss_xx
    b = sum_y / n - m * (sum_x / n)

    if ss_yy == 0:
        r = None
        r2 = None
    else:
        r = ss_xy / math.sqrt(ss_xx * ss_yy)
        r2 = r ** 2

    return m, b, r, r2


def format_line(m, b):
    sign = "+" if b >= 0 else "-"
    return f"y = {m:.4f}x {sign} {abs(b):.4f}"


def run_once():
    while True:
        points = read_points()
        try:
            m, b, r, r2 = least_squares(points)
            break
        except ValueError as error:
            print(error)
            print("Let's enter the data again.\n")

    print()
    print("Least squares regression line:", format_line(m, b))
    if r is None:
        print("r and r^2 are undefined (all y values are the same).")
    else:
        print(f"Correlation coefficient   r   = {r:.4f}")
        print(f"Determination coefficient r^2 = {r2:.4f}")


def main():
    print("Least Squares Regression")
    print("Type e or exit at any prompt to quit.\n")
    while True:
        run_once()
        ask("\nPress Enter to run another data set (or type e to exit): ")
        print()


if __name__ == "__main__":
    main()