#include<stdio.h>
#include "queue.h"



void createQueue(Queue *queue_1) {
    queue_1->count=0;
    queue_1->front = NULL;
    queue_1->rear = NULL;

}

bool isEmpty(Queue *q) {
    return q->front == NULL && q->rear == NULL;
    //or
    //return q->front == NULL; is enough
}