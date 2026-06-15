import 'package:flutter/material.dart';
import '../widgets/stock_card.dart';
import '../services/api_service.dart';
import 'order_screen.dart';

class HomeScreen extends StatelessWidget {
  const HomeScreen({super.key});

  @override
  Widget build(BuildContext context) {
    final api = ApiService();
    return Scaffold(
      appBar: AppBar(
        title: const Text('Stock List'),
        actions: [
          IconButton(
            icon: const Icon(Icons.refresh),
            onPressed: () => api.fetchStocks(),
          ),
        ],
      ),
      body: FutureBuilder<List<Stock>>(
        future: api.fetchStocks(),
        builder: (context, snapshot) {
          if (snapshot.connectionState == ConnectionState.waiting) {
            return const Center(child: CircularProgressIndicator());
          }
          if (snapshot.hasError) {
            return Center(child: Text('Error: ${snapshot.error}'));
          }
          final stocks = snapshot.data ?? [];
          return ListView.builder(
            itemCount: stocks.length,
            itemBuilder: (context, index) {
              final stock = stocks[index];
              return StockCard(stock: stock);
            },
          );
        },
      ),
      floatingActionButton: FloatingActionButton(
        child: const Icon(Icons.add),
        onPressed: () => Navigator.pushNamed(context, '/order'),
      ),
    );
  }
}

class Stock {
  final String symbol;
  final double price;
  final double change;

  Stock({required this.symbol, required this.price, required this.change});
}
