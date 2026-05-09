import 'package:flutter/material.dart';
import '../widgets/stock_card.dart';
import '../services/api_service.dart';
import 'order_screen.dart';

class HomeScreen extends StatefulWidget {
  const HomeScreen({Key? key}) : super(key: key);

  @override
  State<HomeScreen> createState() => _HomeScreenState();
}

class _HomeScreenState extends State<HomeScreen> {
  final List<Map<String, dynamic>> _stocks = [];
  bool _loading = true;

  @override
  void initState() {
    super.initState();
    _fetchStocks();
  }

  Future<void> _fetchStocks() async {
    final api = ApiService();
    final stocks = await api.getStockList();
    setState(() {
      _stocks.clear();
      _stocks.addAll(stocks);
      _loading = false;
    });
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('StockTrade'),
      ),
      body: _loading
          ? const Center(child: CircularProgressIndicator())
          : RefreshIndicator(
              onRefresh: _fetchStocks,
              child: ListView.builder(
                itemCount: _stocks.length,
                itemBuilder: (context, index) {
                  final stock = _stocks[index];
                  return StockCard(
                    symbol: stock['symbol'],
                    name: stock['name'],
                    price: stock['price'],
                    onBuy: () => _navigateToOrder(stock, 'buy'),
                    onSell: () => _navigateToOrder(stock, 'sell'),
                  );
                },
              ),
            ),
    );
  }

  void _navigateToOrder(Map<String, dynamic> stock, String type) {
    Navigator.push(
      context,
      MaterialPageRoute(
        builder: (_) => OrderScreen(
          stock: stock,
          orderType: type,
        ),
      ),
    );
  }
}
