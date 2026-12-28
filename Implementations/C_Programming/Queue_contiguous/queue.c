#include "queue.h"
#include <stdio.h>
#include <stdlib.h>

void createQueue(Queue *queue) {

    queue->count = 0;
    queue->front = 0;
    queue->rear = -1;

}

//Alt
// Queue createQueue(void) {
//     Queue queue = {0};
//     queue.rear = -1;
//     return queue;
// }

bool isEmpty(Queue *q) {
    return q->count == 0;
    //or
    //return q->rear < q->front;
}

bool isFull(Queue *q) {
    return q->rear == MAX-1;
}

int queueSize(Queue *q) {
    return q->count;
}

bool enqueue(Queue *q, char c) {
    if (isFull(q)) {
        printf("Queue is full\n");
        return false;
    }

    q->items[++q->rear] = c;

    q->count++;

    return true;
}

bool serve(Queue *q, char *c) {
    if (isEmpty(q)) {
        printf("Queue is empty\n");
        return false;
    }

    *c = q->items[q->front];
    q->front++;

    q->count--;
    return true;
}

void traverse(Queue *q) {
    if (isEmpty(q)) {
        printf("Queue is empty\n");
    }

    printf("\nQueue is: \n");


    for (int i=0;i<q->count;i++) {
        printf("%c, ", q->items[i]);
    }
}