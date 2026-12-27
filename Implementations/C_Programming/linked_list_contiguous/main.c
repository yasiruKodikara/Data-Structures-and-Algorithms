#include <stdio.h>
#include "ll.h"

int main(void) {

    char holding_variable;

    List list_1 = createList();

    printf("Is the list empty? %d\n",isEmpty(&list_1));

    printf("Is the list full? %d\n",isFull(&list_1));

    printf("List Size %d\n",listSize(&list_1));

    printList(&list_1);

    replaceAt(&list_1, 0, 'A');
    printList(&list_1);

    printf("Requested indexed element is: %c\n",retriveAt(&list_1, 0));

    printf("Insert at? %d\n",insertAt(&list_1, 3, 'D'));

    printList(&list_1);

    insertLast(&list_1, 'G');

    printList(&list_1);

    getAt(&list_1, 3, &holding_variable);
    printf("\n %c", holding_variable);

    deleteAt(&list_1, 3, &holding_variable);

    printList(&list_1);
    printf("\n %c", holding_variable);




    return 0;
}
