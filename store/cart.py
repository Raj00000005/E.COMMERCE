from .models import Product


class Cart:
    """Session-based cart: {product_id: quantity}"""

    def __init__(self, request):
        self.session = request.session
        self.data = self.session.setdefault('cart', {})

    def _save(self):
        self.session.modified = True

    def add(self, pid, qty=1):
        self.data[str(pid)] = self.data.get(str(pid), 0) + qty
        self._save()

    def set(self, pid, qty):
        if qty <= 0:
            self.data.pop(str(pid), None)
        else:
            self.data[str(pid)] = qty
        self._save()

    def clear(self):
        self.session['cart'] = {}
        self._save()

    def items(self):
        products = Product.objects.in_bulk([int(k) for k in self.data])
        for k, qty in self.data.items():
            p = products.get(int(k))
            if p:
                yield {'product': p, 'quantity': qty, 'subtotal': p.price * qty}

    def total(self):
        return sum(i['subtotal'] for i in self.items())

    def __len__(self):
        return sum(self.data.values())
