lines = []
with open("2.in", "r") as f:
    for line in f:
        lines.append(line.strip())
#print(lines)

snafu = {"2": 2, "1": 1, "0": 0, "-": -1, "=": -2}
#snafu2 = {-2: "=", -1: "-", 0: "0", 1: "1", 2: "2"}
#snafumod5 = {3: -2, 4: -1, 0: 0, 1: 1, 2: 2}


def main():
    sum = 0
    for line in lines:
        for i, dgt in enumerate(reversed(line)):
            sum += pow(5, i) * snafu[dgt]

    print(sum)
    print(int_to_snafu(sum))


def int_to_snafu(n):
    snafu_n = ""
    while n > 0:
        x = n % 5
        if 0 <= x <= 2:
            snafu_n = str(x) + snafu_n
            n -= x
        elif x == 3:
            snafu_n = "=" + snafu_n
            n += 2
        elif x == 4:
            snafu_n = "-" + snafu_n
            n += 1
        n = n // 5
    return snafu_n


if __name__ == "__main__":
    main()