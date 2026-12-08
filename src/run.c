#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>

int main(int argc, char **argv) {
    char name[100];

    if (argc < 2) {
        printf("Enter your name\n> ");
        fflush(stdout);
        if (fgets(name, sizeof(name), stdin) == NULL) {
            fprintf(stderr, "Failed to read your name\n");
            return EXIT_FAILURE;
        }


        char *newline = strchr(name, '\n');
        if (newline != NULL) {
            *newline = '\0';
        } else if (!feof(stdin)) {
            int character;
            while ((character = getchar()) != '\n' && character != EOF) {
            }
            fprintf(stderr, "Name is too long\n");
            return EXIT_FAILURE;
        }

        argv[1] = name;
    }

    char *python_argv[] = {
        "./python_binaries-3.15.2/python",
        "src/main.pyc",
        argv[1],
        NULL
    };
    execv(python_argv[0], python_argv);
    perror("Failed to start Python");
    return EXIT_FAILURE;
}