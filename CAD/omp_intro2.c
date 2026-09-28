#include <stdio.h>
#include <stdlib.h>
#include <omp.h>
#include <time.h>


int main(int argc, char *argv[]){

    int x = 0;
    int y = 10;
    
    srand(time(NULL));
    int N = rand()%100;
    printf("%d\n", N);

    #pragma omp parallel num_threads(4) if(N < 100) shared(x) firstprivate(y)
    {

        #pragma omp atomic
        x++;
        printf("y: %d\n", y);
    }

    printf("%d\n", x);

}