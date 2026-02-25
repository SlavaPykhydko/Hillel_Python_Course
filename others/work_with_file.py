with open('file.txt', mode='a+') as f:
    # f.write('Hello World\n')
    f.seek(0)
    print(f.read())
    # print(list(f))

with (
    open('file.txt', mode='r') as f1,
    open('file_2.txt', mode='r') as f2
):
    pass