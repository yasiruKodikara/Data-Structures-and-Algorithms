#include <stdio.h>
#include "queue.h"


int main(void) {
    Queue queue_1;

    createQueue(&queue_1);

    printf("Is queue empty? %d\n", isEmpty(&queue_1));


    return 0;
}
