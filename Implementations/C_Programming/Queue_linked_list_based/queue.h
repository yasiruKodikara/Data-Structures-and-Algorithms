#include <stdbool.h>
#include<stdio.h>

typedef struct node *NODE;
typedef struct node {
    char data;
    NODE next;
}QueueNode;

typedef struct {
    NODE front;
    NODE rear;
    int count;
}Queue;


void createQueue(Queue *);
bool isEmpty(Queue *);