#include <iostream>
#include <cstdlib>
#include <string>
#include <unistd.h>

int main(int argc, char **argv) {
    char name[100];

    if (argc < 2) {
        std::cout << "Enter your name\n> ";
        std::cout.flush();
        if (fgets(name, sizeof(name), stdin) == NULL) {
            std::cerr << "Failed to read your name\n";
            return EXIT_FAILURE;
        }


        std::string name_str(name);
        size_t newline_pos = name_str.find('\n');
        if (newline_pos != std::string::npos) {
            name_str.erase(newline_pos);
        } 
        else if (!feof(stdin)) {
            int character;
            while ((character = getchar()) != '\n' && character != EOF) {
            }
            std::cerr << "Name is too long\n";
            return EXIT_FAILURE;
        }

        argv[1] = const_cast<char*>(name_str.c_str());
    }

    std::string python_argv[] = {
        "python3",
        "src/main.pyc",
        argv[1],
        ""
    };
    char *argv_exec[4];
    for (int i = 0; i < 3; ++i) {
        argv_exec[i] = const_cast<char*>(python_argv[i].c_str());
    }
    argv_exec[3] = NULL;
    execv(argv_exec[0], argv_exec);
    perror("Failed to start Python");
    return EXIT_FAILURE;
}