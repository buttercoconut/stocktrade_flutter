import 'package:flutter/material.dart';
import '../widgets/order_button.dart';

class OrderScreen extends StatefulWidget {
  final Map<String, dynamic> stock;
  final String orderType; // 'buy' or 'sell'

  const OrderScreen({Key? key, required this.stock, required this.orderType})
      : super(key: key);

  @override
  State<OrderScreen> createState() => _OrderScreenState();
}

class _OrderScreenState extends State<OrderScreen> {
  final _quantityController = TextEditingController();
  bool _submitting = false;

  @override
  void dispose() {
    _quantityController.dispose();
    super.dispose();
  }

  Future<void> _submitOrder() async {
    final qty = int.tryParse(_quantityController.text) ?? 0;
    if (qty <= 0) return;
    setState(() {
      _submitting = true;
    });
    // TODO: call API
    await Future.delayed(const Duration(seconds: 1));
    setState(() {
      _submitting = false;
    });
    Navigator.pop(context);
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: Text('${widget.orderType.toUpperCase()} ${widget.stock['symbol']}'),
      ),
      body: Padding(
        padding: const EdgeInsets.all(16.0),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Text(
              widget.stock['name'],
              style: Theme.of(context).textTheme.headline6,
            ),
            const SizedBox(height: 8),
            Text('Symbol: ${widget.stock['symbol']}'),
            const SizedBox(height: 16),
            TextField(
              controller: _quantityController,
              keyboardType: TextInputType.number,
              decoration: const InputDecoration(
                labelText: 'Quantity',
                border: OutlineInputBorder(),
              ),
            ),
            const SizedBox(height: 16),
            OrderButton(
              label: widget.orderType == 'buy' ? 'Buy' : 'Sell',
              onPressed: _submitting ? null : _submitOrder,
            ),
          ],
        ),
      ),
    );
  }
}
