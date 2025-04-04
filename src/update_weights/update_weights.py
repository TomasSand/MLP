

class Update_weight:
    pass
    # Aggiornamento dei parametri con gradient descent
    def update_parameters(self, grads, learning_rate):
        L = len(self.parameters) // 2  # Numero totale di layer

        for i in range(1, L + 1):  # Itera su tutti i layer (1, 2, ..., L)
            self.parameters[f'W{i}'] -= learning_rate * grads[f'dW{i}']
            self.parameters[f'b{i}'] -= learning_rate * grads[f'db{i}']



