#include <stdio.h>
#include <string.h>

int main(void) {
    char source[] = "Holberton";
    // Bug: buffer too small for null terminator '\0'
    char dest[9];
    int i;

    for (i = 0; i < strlen(source); i++) {
        dest[i] = source[i];
    }
    // Missing null terminator causes undefined behavior when printing
    printf("Copied string: %s\n", dest);
    return 0;
}
