#include<iostream>
#include <omp.h>
#include <math.h>

using namespace std;

int main(int argc, char* argv[]){

    int N = stoi(argv[1]);

    double sum = 0;
    
    #pragma omp parallel
    {
        #pragma omp for reduction(+:sum)
        for(int m=0; m<N; m++){
            sum += sin(M_PI*double(m)/N);
        }
    }

    cout.precision(15);
    cout << M_PI*sum/N << endl;

    return 0;
}
