#include <stdio.h>
#include <stdlib.h>
#include <omp.h>

void merge(int *v, int left, int mid, int right)
{
    int n1 = mid - left + 1;
    int n2 = right - mid;

    int *L = malloc(n1 * sizeof(int));
    int *R = malloc(n2 * sizeof(int));

    for (int i = 0; i < n1; i++)
        L[i] = v[left + i];

    for (int j = 0; j < n2; j++)
        R[j] = v[mid + 1 + j];

    int i = 0, j = 0, k = left;

    while (i < n1 && j < n2) {
        if (L[i] <= R[j])
            v[k++] = L[i++];
        else
            v[k++] = R[j++];
    }

    while (i < n1)
        v[k++] = L[i++];

    while (j < n2)
        v[k++] = R[j++];

    free(L);
    free(R);
}

void merge_sort(int *v, int left, int right)
{
    if (left >= right)
        return;

    int mid = left + (right - left) / 2;

    #pragma omp task
    merge_sort(v, left, mid);

    #pragma omp task
    merge_sort(v, mid + 1, right);

    #pragma omp taskwait

    merge(v, left, mid, right);
}

int main(int argc, char *argv[])
{
    if (argc != 2) {
        printf("Uso: %s <tamanho>\n", argv[0]);
        return 1;
    }

    int n = atoi(argv[1]);

    int *v = malloc(n * sizeof(int));

    if (v == NULL) {
        printf("Erro ao alocar memória.\n");
        return 1;
    }

    // Exemplo de inicialização
    for (int i = 0; i < n; i++)
        v[i] = rand() % 100;

    double inicio = omp_get_wtime();

    #pragma omp parallel
    {
        #pragma omp single
        {
            merge_sort(v, 0, n - 1);
        }
    }

    double fim = omp_get_wtime();

    printf("Tempo: %f segundos\n", fim - inicio);

    // Verificação
    int ordenado = 1;

    for (int i = 1; i < n; i++) {
        if (v[i - 1] > v[i]) {
            ordenado = 0;
            break;
        }
        printf("%d ", v[i]);
    }

    printf("\nOrdenado: %s\n", ordenado ? "sim" : "nao");

    free(v);

    return 0;
}