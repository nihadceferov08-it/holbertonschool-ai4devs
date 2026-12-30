#include <stdio.h>
#include <string.h>

int main(void) {
    char source[] = "Holberton";
    char dest[sizeof(source)];
    size_t i;

    for (i = 0; i < strlen(source); i++) {
        dest[i] = source[i];
    }
    dest[i] = '\0';

    printf("Copied string: %s\n", dest);
    return 0;
}
