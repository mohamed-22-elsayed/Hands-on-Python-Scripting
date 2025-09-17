
def read_file(file_path):
    try:
        file = open(file_path, 'r')
        what_need = input("Enter what you need to read (all/specific line/some line): ").strip().lower()
        content = file.readlines()
        file.close()
        if what_need == "all":
            return content
        elif what_need == "spec":
            line_number = int(input("Enter the line number to read: ")) - 1
            return [content[line_number]] if 0 <= line_number < len(content) else None
        elif what_need == "some":
            start_line = int(input("Enter the start line number: ")) - 1
            end_line = int(input("Enter the end line number: ")) - 1
            return content[start_line:end_line + 1] if 0 <= start_line < len(content) and 0 <= end_line < len(content) else None
    except Exception as error:
        print("Error reading file:", error)
        return None

def write_file(file_path):
    try:
        what_need = input("Enter what you need to write (overwrite/in/append/multi): ").strip().lower()
        if what_need == "overwrite":
            content = input("Enter the content to write: ")
            file = open(file_path, 'w')
            file.write(content + "\n")
            file.close()
        elif what_need == "append":
            content = input("Enter the content to append: ")
            file = open(file_path, 'a')
            file.write(content + "\n")
            file.close()
        elif what_need == "in":
            line_number = int(input("Enter the line number to write: ")) - 1
            content = input("Enter the content to write: ")
            file = open(file_path, 'r')
            lines = file.readlines()
            file.close()
            if 0 <= line_number < len(lines):
                lines[line_number] = content + "\n"
            else:
                lines.append(content + "\n")
            file = open(file_path, 'w')
            file.writelines(lines)
            file.close()
        elif what_need == "multi":
            num_lines = int(input("Enter number of lines to write: "))
            lines_to_write = []
            for i in range(num_lines):
                line = input(f"Enter line {i+1}: ")
                lines_to_write.append(line + "\n")
            file = open(file_path, 'a')
            file.writelines(lines_to_write)
            file.close()
        else:
            print("Invalid option!")
    except Exception as error:
        print("Error writing to file:", error)


def append_file(file_path, content):
    try:
        file = open(file_path, 'a')
        file.writelines(content)
        file.close()
    except Exception as error:
        print("Error appending to file:", error)

type_of_permission = input("Enter the type of permission (read/write/append): ").strip().lower()

if type_of_permission == 'read':
    file_path = input("Enter the file path to read: ")
    content = read_file(file_path)
    if content:
        print("File Content:")
        for line in content:
            print(line.strip())
elif type_of_permission == 'write':
    file_path = input("Enter the file path to write: ")
    write_file(file_path)
elif type_of_permission == 'append':
    file_path = input("Enter the file path to append: ")
    content = input("Enter the content to append: ")
    append_file(file_path, content)
else:
    print("Invalid permission type.")