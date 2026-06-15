import 'package:flutter/material.dart';
import '../widgets/order_button.dart';
import '../services/api_service.dart';

class OrderScreen extends StatefulWidget {
  const OrderScreen({super.key});

  @override
  State<OrderScreen> createState() => _OrderScreenState();
}

class _OrderScreenState extends State<OrderScreen> {
  final _formKey = GlobalKey<FormState>();
  final TextEditingController _symbolController = TextEditingController();
  final TextEditingController _quantityController = TextEditingController();
  String _orderType = 'Buy';
  bool _isSubmitting = false;

  void _submit() async {
    if (!_formKey.currentState!.validate()) return;
    setState(() => _isSubmitting = true);
    final api = ApiService();
    try {
      await api.placeOrder(
        _symbolController.text,
        int.parse(_quantityController.text),
        _orderType,
      );
      ScaffoldMessenger.of(context).showSnackBar(
        const SnackBar(content: Text('Order placed successfully')),
      );
      Navigator.pop(context);
    } catch (e) {
      ScaffoldMessenger.of(context).showSnackBar(
        SnackBar(content: Text('Order failed: $e')),
      );
    } finally {
      setState(() => _isSubmitting = false);
    }
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Place Order')),
      body: Padding(
        padding: const EdgeInsets.all(16.0),
        child: Form(
          key: _formKey,
          child: Column(
            children: [
              TextFormField(
                controller: _symbolController,
                decoration: const InputDecoration(labelText: 'Symbol'),
                validator: (value) => value!.isEmpty ? 'Enter symbol' : null,
              ),
              TextFormField(
                controller: _quantityController,
                decoration: const InputDecoration(labelText: 'Quantity'),
                keyboardType: TextInputType.number,
                validator: (value) => value!.isEmpty ? 'Enter quantity' : null,
              ),
              const SizedBox(height: 16),
              DropdownButtonFormField<String>(
                value: _orderType,
                items: const [
                  DropdownMenuItem(value: 'Buy', child: Text('Buy')),
                  DropdownMenuItem(value: 'Sell', child: Text('Sell')),
                ],
                onChanged: (val) => setState(() => _orderType = val!),
                decoration: const InputDecoration(labelText: 'Order Type'),
              ),
              const SizedBox(height: 20),
              _isSubmitting
                  ? const CircularProgressIndicator()
                  : OrderButton(onPressed: _submit),
            ],
          ),
        ),
      ),
    );
  }
}
