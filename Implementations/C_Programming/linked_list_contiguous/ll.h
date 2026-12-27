#define MAX 10
#include <stdbool.h>


typedef struct {
    int count;
    char entry[MAX];

}List;

List createList(void);
bool isEmpty(List *);
bool isFull(List *);
int listSize(List *);
void printList(List *);
bool replaceAt(List *, int, char);
char retriveAt(List *, int);
bool insertAt(List *, int, char);
bool insertLast(List *, char);
bool getAt(List *, int, char *);
bool deleteAt(List *, int, char *);