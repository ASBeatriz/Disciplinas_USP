#include <stdio.h>
#include <stdlib.h>
#include <omp.h>

int main(){
    int soma=0;

    #pragma omp parallel for reduction(+:soma) 
    for(int i=0; i<5; i++){
        soma += 1;
    }

    printf("%d\n", soma);
}