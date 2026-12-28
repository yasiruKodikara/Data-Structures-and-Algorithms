#include <stdbool.h>
#define MAX 5


typedef struct {
    int count;
    int front;
    int rear;
    char items[MAX];
}Queue;


void createQueue(Queue *);
// Queue createQueue(void);
bool isEmpty(Queue *);
bool isFull(Queue *);
int queueSize(Queue *);
bool enqueue(Queue *,char);
bool serve(Queue *, char *);

void traverse(Queue *);