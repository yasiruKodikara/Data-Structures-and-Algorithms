#include <stdio.h>

#include "queue.h"

int main(void) {

    char holding_variable;
    Queue queue_1;
    createQueue(&queue_1);

    printf("Is empty? %d\n",isEmpty(&queue_1));
    printf("Is full? %d\n",isFull(&queue_1));

    enqueue(&queue_1,'1');
    enqueue(&queue_1,'B');
    enqueue(&queue_1,'C');
    enqueue(&queue_1,'6');
    enqueue(&queue_1,'56');
    enqueue(&queue_1,'D');

    printf("Queue size: %d\n",queueSize(&queue_1));

    printf("Successfully served? %d\n",serve(&queue_1,&holding_variable));

    printf("Queue size: %d\n",queueSize(&queue_1));


    traverse(&queue_1);



    return 0;
}
