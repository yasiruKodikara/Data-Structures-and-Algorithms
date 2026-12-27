
#include "ll.h"
#include <stdio.h>

List createList() {
    List list = {0};
    return list;
}

bool isEmpty(List *l1) {
    return l1->count==0;
}

bool isFull(List *l1) {
    return l1->count==MAX;
}

int listSize(List *list) {
    return list->count;
}

void printList(List *list) {
    printf("List [");
    for (int i=0; i<list->count; i++) {
        printf("%c, ",list->entry[i]);
    }
    printf("]\n");
}

bool replaceAt(List *list, int index, char c) {
    if (index<0 || index>=list->count) {
        printf("\nIndex out of bounds\n");
        return false;
    }

    list->entry[index] = c;
    return true;
}

char retriveAt(List *list, int index) {
    if (index<0 || index>list->count) {
        printf("\nIndex out of bounds\n");
    }

    return list->entry[index];
}

bool insertAt(List *list, int index, char c) {

    if (isFull(list)) {
        printf("\nList is full\n");
        return false;
    }

    if (index<0 || index>list->count) {
        printf("\nIndex out of bounds\n");
        return false;
    }

    for (int i=list->count; i>index; i--) {
        list->entry[i] = list->entry[i-1];
    }
    list->entry[index] = c;
    list->count++;
    return true;
}

bool insertLast(List *list, char c) {
    if (list->count==MAX) {
        printf("\nIndex out of bounds\n");
        return false;
    }

    list->entry[list->count++] = c;
    return true;
}

extern char holding_variable;
bool getAt(List *list, int index, char *holding_variable) {
    if (index<0 || index>list->count) {
        printf("\nIndex out of bounds\n");
        return false;
    }

    *holding_variable = list->entry[index];
    return true;
}

bool deleteAt(List *list, int index, char *c) {
    if (index<0 || index>=list->count) {
        printf("\nIndex out of bounds\n");
        return false;
    }

    *c = list->entry[index];
    for (int i=index; i<list->count-1; i++) {
        list->entry[i] = list->entry[i+1];
    }

    list->count--;
    return true;

}

