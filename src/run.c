#include <stdio.h>
#include <stdlib.h>

int main() {
    printf("Enter your name\n> ");
    char name[100];
    scanf("%s", name);
    char command[200];
    snprintf(command, sizeof(command), "./python_binaries-3.15.2/python src/main.pyc %s", name);
    system(command);
    return 0;
}