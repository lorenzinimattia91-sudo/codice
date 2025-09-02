// Flutter single-file demo app for "Sabor Latino Dance Experience SRLS"
// NOTE: This is a self-contained example meant to be pasted into lib/main.dart
// of a new Flutter project. No external packages required.
// It provides:
// - Splash/Intro
// - Login/Register (user) + fixed ADMIN login (username: ADMIN, password: ADMIN)
// - Admin dashboard: list users, edit subscription (plan, sede, scadenza, rate, rate dates), mark payment, mark moroso
// - User home: shows CF, subscription status, next payment date, suspended/moroso states
// - Pseudo Codice Fiscale generator (for production, replace with full algorithm + codici catastali lookup)
//
// Colors: black, white, red, green as requested.
//
// To run:
// 1) flutter create sabor_latino_demo
// 2) replace lib/main.dart with this file content
// 3) flutter run

import 'package:flutter/material.dart';
import 'dart:math';

void main() {
  runApp(const SaborLatinoApp());
}

// ===== THEME =====
class AppColors {
  static const Color black = Colors.black;
  static const Color white = Colors.white;
  static const Color red = Colors.red;
  static const Color green = Colors.green;
}

ThemeData buildTheme() {
  final base = ThemeData(brightness: Brightness.dark, useMaterial3: true);
  return base.copyWith(
    colorScheme: ColorScheme.fromSeed(
      seedColor: AppColors.red,
      brightness: Brightness.dark,
      primary: AppColors.red,
      secondary: AppColors.green,
    ),
    scaffoldBackgroundColor: AppColors.black,
    appBarTheme: const AppBarTheme(
      backgroundColor: Colors.black,
      foregroundColor: Colors.white,
      elevation: 0,
    ),
    inputDecorationTheme: InputDecorationTheme(
      filled: true,
      fillColor: Colors.white10,
      border: OutlineInputBorder(
        borderRadius: BorderRadius.circular(14),
        borderSide: const BorderSide(color: Colors.white24),
      ),
      focusedBorder: OutlineInputBorder(
        borderRadius: BorderRadius.circular(14),
        borderSide: const BorderSide(color: Colors.redAccent),
      ),
    ),
    elevatedButtonTheme: ElevatedButtonThemeData(
      style: ElevatedButton.styleFrom(
        backgroundColor: AppColors.red,
        foregroundColor: AppColors.white,
        shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(16)),
        padding: const EdgeInsets.symmetric(horizontal: 18, vertical: 14),
      ),
    ),
    chipTheme: const ChipThemeData(
      backgroundColor: Colors.white12,
      selectedColor: Colors.green,
      labelStyle: TextStyle(color: Colors.white),
    ),
    snackBarTheme: const SnackBarThemeData(
      backgroundColor: Colors.white,
      contentTextStyle: TextStyle(color: Colors.black),
    ),
  );
}

class SaborLatinoApp extends StatefulWidget {
  const SaborLatinoApp({super.key});
  @override
  State<SaborLatinoApp> createState() => _SaborLatinoAppState();
}

class _SaborLatinoAppState extends State<SaborLatinoApp> {
  final AppState app = AppState();

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'Sabor Latino Dance Experience',
      debugShowCheckedModeBanner: false,
      theme: buildTheme(),
      home: SplashScreen(onDone: () {
        Navigator.of(context).pushReplacement(
          MaterialPageRoute(builder: (_) => AuthScreen(app: app)),
        );
      }),
    );
  }
}

// ===== MODELS & STATE =====

enum Sede { livorno, pisa, empoli, soloMasterclass }

extension SedeX on Sede {
  String get label => switch (this) {
        Sede.livorno => 'Livorno',
        Sede.pisa => 'Pisa',
        Sede.empoli => 'Empoli',
        Sede.soloMasterclass => 'Solo Masterclass',
      };
}

enum AbbonamentoTipo { smartStart, mensile, annuale, premium }

extension AbbonamentoTipoX on AbbonamentoTipo {
  String get label => switch (this) {
        AbbonamentoTipo.smartStart => 'Smart Start',
        AbbonamentoTipo.mensile => 'Mensile',
        AbbonamentoTipo.annuale => 'Annuale',
        AbbonamentoTipo.premium => 'Premium',
      };
}

enum Rateale { noRate, due, tre, quattro }

extension RatealeX on Rateale {
  String get label => switch (this) {
        Rateale.noRate => 'No',
        Rateale.due => '2 rate',
        Rateale.tre => '3 rate',
        Rateale.quattro => '4 rate',
      };
  int get count => switch (this) {
        Rateale.noRate => 0,
        Rateale.due => 2,
        Rateale.tre => 3,
        Rateale.quattro => 4,
      };
}

enum SubStatus { attivo, scaduto, sospeso, moroso }

class Rata {
  DateTime scadenza;
  bool pagata;
  Rata({required this.scadenza, this.pagata = false});
}

class Abbonamento {
  AbbonamentoTipo? tipo;
  Sede? sede;
  DateTime? scadenza;
  Rateale rateale = Rateale.noRate;
  List<Rata> rate = [];
  bool get haRate => rateale != Rateale.noRate;

  DateTime? prossimaRataDaPagare() {
    for (final r in rate) {
      if (!r.pagata) return r.scadenza;
    }
    return null;
  }

  SubStatus status(DateTime now) {
    // Order of precedence: moroso > sospeso > scaduto > attivo is handled outside.
    if (scadenza == null) return SubStatus.scaduto;
    if (now.isAfter(scadenza!)) return SubStatus.scaduto;
    final next = prossimaRataDaPagare();
    if (next != null && now.isAfter(next)) return SubStatus.sospeso;
    return SubStatus.attivo;
  }
}

class Utente {
  String username;
  String password;
  String nome;
  String cognome;
  String sesso; // 'M' or 'F'
  DateTime dataNascita;
  String luogoNascita;
  String telefono;
  String codiceFiscale;
  Abbonamento abbonamento = Abbonamento();
  bool moroso = false;

  Utente({
    required this.username,
    required this.password,
    required this.nome,
    required this.cognome,
    required this.sesso,
    required this.dataNascita,
    required this.luogoNascita,
    required this.telefono,
    required this.codiceFiscale,
  });
}

class AppState extends ChangeNotifier {
  // In-memory store
  final List<Utente> _utenti = [];

  List<Utente> get utenti => List.unmodifiable(_utenti);

  // Authentication
  Utente? _currentUser;
  bool get isAdmin => _isAdmin;
  bool _isAdmin = false;

  Utente? get currentUser => _currentUser;

  void logout() {
    _currentUser = null;
    _isAdmin = false;
    notifyListeners();
  }

  void loginAdmin(String username, String password) {
    if (username == 'ADMIN' && password == 'ADMIN') {
      _isAdmin = true;
      _currentUser = null;
      notifyListeners();
    } else {
      throw Exception('Credenziali admin errate');
    }
  }

  void loginUser(String username, String password) {
    final u = _utenti.firstWhere(
      (e) => e.username == username && e.password == password,
      orElse: () => throw Exception('Credenziali utente errate'),
    );
    _currentUser = u;
    _isAdmin = false;
    notifyListeners();
  }

  void registraUtente(Utente u) {
    if (_utenti.any((e) => e.username == u.username)) {
      throw Exception('Username già esistente');
    }
    // On registration: abbonamento scaduto by default
    u.abbonamento.scadenza = DateTime.now().subtract(const Duration(days: 1));
    _utenti.add(u);
    notifyListeners();
  }

  // Admin ops
  void aggiornaAbbonamento(
    Utente u, {
    required AbbonamentoTipo tipo,
    required Sede sede,
    required DateTime scadenza,
    required Rateale rateale,
    required List<DateTime> scadenzeRate,
  }) {
    u.abbonamento
      ..tipo = tipo
      ..sede = sede
      ..scadenza = scadenza
      ..rateale = rateale
      ..rate = scadenzeRate.map((d) => Rata(scadenza: d)).toList();
    u.moroso = false; // reset if was moroso
    notifyListeners();
  }

  void marcaPagamentoRata(Utente u, int index) {
    if (index >= 0 && index < u.abbonamento.rate.length) {
      u.abbonamento.rate[index].pagata = true;
      notifyListeners();
    }
  }

  void pagamentoEffettuatoRenew(Utente u, DateTime nuovaScadenza) {
    u.abbonamento.scadenza = nuovaScadenza;
    u.abbonamento.rate = u.abbonamento.rate; // keep as-is
    u.moroso = false;
    notifyListeners();
  }

  void setMoroso(Utente u) {
    u.moroso = true;
    notifyListeners();
  }
}

// ===== CF (Codice Fiscale) - Simplified/Pseudo =====
String generaCF({
  required String nome,
  required String cognome,
  required DateTime data,
  required String sesso, // 'M' or 'F'
  required String luogo,
}) {
  String consonanti(String s) =>
      s.toUpperCase().replaceAll(RegExp(r'[^A-Z]'), '').replaceAll(RegExp(r'[AEIOU]'), '');
  String vocali(String s) =>
      s.toUpperCase().replaceAll(RegExp(r'[^A-Z]'), '').replaceAll(RegExp(r'[^AEIOU]'), '');

  String codCognome() {
    final c = consonanti(cognome);
    final v = vocali(cognome);
    final base = (c + v + 'XXX').substring(0, 3);
    return base;
  }

  String codNome() {
    final c = consonanti(nome);
    if (c.length >= 4) {
      // take 1st, 3rd, 4th
      return (c[0] + c[2] + c[3]);
    }
    final v = vocali(nome);
    final base = (c + v + 'XXX').substring(0, 3);
    return base;
  }

  const mesi = {
    1: 'A', 2: 'B', 3: 'C', 4: 'D', 5: 'E', 6: 'H', 7: 'L', 8: 'M', 9: 'P', 10: 'R', 11: 'S', 12: 'T'
  };

  String codData() {
    final yy = data.year % 100;
    final mm = mesi[data.month] ?? 'X';
    int gg = data.day;
    if (sesso.toUpperCase() == 'F') gg += 40;
    return yy.toString().padLeft(2, '0') + mm + gg.toString().padLeft(2, '0');
  }

  String codLuogo() {
    // Placeholder deterministic 4-char pseudo-code from luogo string
    // For production, replace with Codice Catastale lookup (e.g., Firenze = D612, Livorno = E625, Pisa = G702, Empoli = D403, etc.)
    final up = luogo.toUpperCase().replaceAll(RegExp(r'[^A-Z]'), '');
    int hash = 0;
    for (var rune in up.runes) {
      hash = (hash * 31 + rune) & 0x7FFFFFFF;
    }
    const alphabet = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ';
    String p(int shift) => alphabet[(hash >> shift) % 26];
    return p(0) + p(5) + p(10) + p(15);
  }

  // Omitting full control character check-digit for brevity; add 'X' as placeholder
  final cf = codCognome() + codNome() + codData() + codLuogo() + 'X';
  return cf;
}

// ===== SCREENS =====

class SplashScreen extends StatefulWidget {
  final VoidCallback onDone;
  const SplashScreen({super.key, required this.onDone});

  @override
  State<SplashScreen> createState() => _SplashScreenState();
}

class _SplashScreenState extends State<SplashScreen> with SingleTickerProviderStateMixin {
  late final AnimationController _c;
  late final Animation<double> _scale;

  @override
  void initState() {
    super.initState();
    _c = AnimationController(vsync: this, duration: const Duration(milliseconds: 900));
    _scale = CurvedAnimation(parent: _c, curve: Curves.easeOutBack);
    _c.forward();
    Future.delayed(const Duration(milliseconds: 1200), widget.onDone);
  }

  @override
  void dispose() {
    _c.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: Stack(
        children: [
          Container(color: AppColors.black),
          Center(
            child: ScaleTransition(
              scale: _scale,
              child: Column(
                mainAxisSize: MainAxisSize.min,
                children: const [
                  Text(
                    'Sabor Latino\nDance Experience',
                    textAlign: TextAlign.center,
                    style: TextStyle(fontSize: 36, fontWeight: FontWeight.bold, color: Colors.white),
                  ),
                  SizedBox(height: 12),
                  Text(
                    'La prima catena di salsa e bachata in Toscana\nAl prezzo più basso d\'Italia',
                    textAlign: TextAlign.center,
                    style: TextStyle(fontSize: 16, color: Colors.white70),
                  ),
                ],
              ),
            ),
          ),
          Positioned(
            bottom: 32,
            left: 16,
            right: 16,
            child: ElevatedButton(
              onPressed: widget.onDone,
              child: const Text('ACCEDI / REGISTRATI'),
            ),
          )
        ],
      ),
    );
  }
}

class AuthScreen extends StatefulWidget {
  final AppState app;
  const AuthScreen({super.key, required this.app});

  @override
  State<AuthScreen> createState() => _AuthScreenState();
}

class _AuthScreenState extends State<AuthScreen> with SingleTickerProviderStateMixin {
  late TabController _tabs;

  @override
  void initState() {
    super.initState();
    _tabs = TabController(length: 2, vsync: this);
  }

  @override
  void dispose() {
    _tabs.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Sabor Latino – Accesso'),
        bottom: TabBar(controller: _tabs, tabs: const [Tab(text: 'Login'), Tab(text: 'Registrati')]),
      ),
      body: ChangeNotifierProvider(
        app: widget.app,
        child: TabBarView(
          controller: _tabs,
          children: const [LoginTab(), RegisterTab()],
        ),
      ),
    );
  }
}

// Simple provider without external packages
class ChangeNotifierProvider extends InheritedWidget {
  final AppState app;
  const ChangeNotifierProvider({super.key, required this.app, required super.child}) : super();

  static AppState of(BuildContext context) {
    final p = context.dependOnInheritedWidgetOfExactType<ChangeNotifierProvider>();
    assert(p != null, 'Provider not found');
    return p!.app;
  }

  @override
  bool updateShouldNotify(ChangeNotifierProvider oldWidget) => app != oldWidget.app;
}

class LoginTab extends StatefulWidget {
  const LoginTab({super.key});
  @override
  State<LoginTab> createState() => _LoginTabState();
}

class _LoginTabState extends State<LoginTab> {
  final _form = GlobalKey<FormState>();
  final _user = TextEditingController();
  final _pass = TextEditingController();
  bool _isAdmin = false;

  void _submit() {
    if (!_form.currentState!.validate()) return;
    final app = ChangeNotifierProvider.of(context);
    try {
      if (_isAdmin) {
        app.loginAdmin(_user.text.trim(), _pass.text);
        Navigator.of(context).pushReplacement(MaterialPageRoute(builder: (_) => AdminHome(app: app)));
      } else {
        app.loginUser(_user.text.trim(), _pass.text);
        Navigator.of(context).pushReplacement(MaterialPageRoute(builder: (_) => UserHome(app: app)));
      }
    } catch (e) {
      ScaffoldMessenger.of(context).showSnackBar(SnackBar(content: Text(e.toString())));
    }
  }

  @override
  Widget build(BuildContext context) {
    return Padding(
      padding: const EdgeInsets.all(16),
      child: Form(
        key: _form,
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            SwitchListTile(
              title: const Text('Login Admin'),
              subtitle: const Text('ADMIN / ADMIN'),
              value: _isAdmin,
              onChanged: (v) => setState(() => _isAdmin = v),
            ),
            const SizedBox(height: 8),
            TextFormField(
              controller: _user,
              decoration: const InputDecoration(labelText: 'Username'),
              validator: (v) => v == null || v.trim().isEmpty ? 'Inserisci username' : null,
            ),
            const SizedBox(height: 8),
            TextFormField(
              controller: _pass,
              decoration: const InputDecoration(labelText: 'Password'),
              obscureText: true,
              validator: (v) => v == null || v.isEmpty ? 'Inserisci password' : null,
            ),
            const SizedBox(height: 16),
            ElevatedButton(onPressed: _submit, child: const Text('Accedi')),
          ],
        ),
      ),
    );
  }
}

class RegisterTab extends StatefulWidget {
  const RegisterTab({super.key});
  @override
  State<RegisterTab> createState() => _RegisterTabState();
}

class _RegisterTabState extends State<RegisterTab> {
  final _form = GlobalKey<FormState>();
  final _user = TextEditingController();
  final _pass = TextEditingController();
  final _nome = TextEditingController();
  final _cognome = TextEditingController();
  final _telefono = TextEditingController();
  final _luogo = TextEditingController();
  DateTime? _dob;
  String _sesso = 'M';
  String _cf = '';

  void _calcolaCF() {
    if (_dob == null) {
      ScaffoldMessenger.of(context).showSnackBar(const SnackBar(content: Text('Seleziona data di nascita')));
      return;
    }
    setState(() {
      _cf = generaCF(
        nome: _nome.text,
        cognome: _cognome.text,
        data: _dob!,
        sesso: _sesso,
        luogo: _luogo.text,
      );
    });
  }

  void _submit() {
    if (!_form.currentState!.validate() || _dob == null) {
      ScaffoldMessenger.of(context).showSnackBar(const SnackBar(content: Text('Compila tutti i campi')));
      return;
    }
    final app = ChangeNotifierProvider.of(context);
    try {
      final u = Utente(
        username: _user.text.trim(),
        password: _pass.text,
        nome: _nome.text.trim(),
        cognome: _cognome.text.trim(),
        sesso: _sesso,
        dataNascita: _dob!,
        luogoNascita: _luogo.text.trim(),
        telefono: _telefono.text.trim(),
        codiceFiscale: _cf.isNotEmpty ? _cf : generaCF(
          nome: _nome.text,
          cognome: _cognome.text,
          data: _dob!,
          sesso: _sesso,
          luogo: _luogo.text,
        ),
      );
      app.registraUtente(u);
      ScaffoldMessenger.of(context).showSnackBar(const SnackBar(content: Text('Registrazione completata')));
    } catch (e) {
      ScaffoldMessenger.of(context).showSnackBar(SnackBar(content: Text(e.toString())));
    }
  }

  @override
  Widget build(BuildContext context) {
    return SingleChildScrollView(
      padding: const EdgeInsets.all(16),
      child: Form(
        key: _form,
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            Row(children: [
              Expanded(
                child: TextFormField(
                  controller: _user,
                  decoration: const InputDecoration(labelText: 'Username'),
                  validator: (v) => v == null || v.trim().isEmpty ? 'Obbligatorio' : null,
                ),
              ),
              const SizedBox(width: 8),
              Expanded(
                child: TextFormField(
                  controller: _pass,
                  decoration: const InputDecoration(labelText: 'Password'),
                  obscureText: true,
                  validator: (v) => v == null || v.isEmpty ? 'Obbligatorio' : null,
                ),
              ),
            ]),
            const SizedBox(height: 8),
            Row(children: [
              Expanded(
                child: TextFormField(
                  controller: _nome,
                  decoration: const InputDecoration(labelText: 'Nome'),
                  validator: (v) => v == null || v.trim().isEmpty ? 'Obbligatorio' : null,
                ),
              ),
              const SizedBox(width: 8),
              Expanded(
                child: TextFormField(
                  controller: _cognome,
                  decoration: const InputDecoration(labelText: 'Cognome'),
                  validator: (v) => v == null || v.trim().isEmpty ? 'Obbligatorio' : null,
                ),
              ),
            ]),
            const SizedBox(height: 8),
            Row(children: [
              Expanded(
                child: InkWell(
                  onTap: () async {
                    final now = DateTime.now();
                    final picked = await showDatePicker(
                      context: context,
                      firstDate: DateTime(1900),
                      lastDate: DateTime(now.year - 10),
                      initialDate: DateTime(now.year - 18, 1, 1),
                    );
                    if (picked != null) setState(() => _dob = picked);
                  },
                  child: InputDecorator(
                    decoration: const InputDecoration(labelText: 'Data di nascita'),
                    child: Text(_dob == null ? 'Seleziona' : _dob!.toIso8601String().split('T').first),
                  ),
                ),
              ),
              const SizedBox(width: 8),
              Expanded(
                child: TextFormField(
                  controller: _luogo,
                  decoration: const InputDecoration(labelText: 'Luogo di nascita'),
                  validator: (v) => v == null || v.trim().isEmpty ? 'Obbligatorio' : null,
                ),
              ),
            ]),
            const SizedBox(height: 8),
            TextFormField(
              controller: _telefono,
              decoration: const InputDecoration(labelText: 'Telefono'),
              keyboardType: TextInputType.phone,
              validator: (v) => v == null || v.trim().isEmpty ? 'Obbligatorio' : null,
            ),
            const SizedBox(height: 8),
            Row(children: [
              const Text('Sesso:'),
              const SizedBox(width: 12),
              ChoiceChip(
                label: const Text('M'),
                selected: _sesso == 'M',
                onSelected: (_) => setState(() => _sesso = 'M'),
              ),
              const SizedBox(width: 8),
              ChoiceChip(
                label: const Text('F'),
                selected: _sesso == 'F',
                onSelected: (_) => setState(() => _sesso = 'F'),
              ),
            ]),
            const SizedBox(height: 8),
            Row(children: [
              Expanded(
                child: TextFormField(
                  readOnly: true,
                  decoration: InputDecoration(
                    labelText: 'Codice Fiscale (auto)',
                    hintText: _cf.isEmpty ? 'Premi Calcola' : _cf,
                  ),
                ),
              ),
              const SizedBox(width: 8),
              ElevatedButton(onPressed: _calcolaCF, child: const Text('Calcola')),
            ]),
            const SizedBox(height: 16),
            ElevatedButton(onPressed: _submit, child: const Text('Registrati')),
          ],
        ),
      ),
    );
  }
}

class UserHome extends StatelessWidget {
  final AppState app;
  const UserHome({super.key, required this.app});

  @override
  Widget build(BuildContext context) {
    final u = app.currentUser!;
    final now = DateTime.now();
    SubStatus status = u.moroso ? SubStatus.moroso : u.abbonamento.status(now);
    final nextPayment = u.abbonamento.prossimaRataDaPagare();

    Color badgeColor = switch (status) {
      SubStatus.attivo => AppColors.green,
      SubStatus.scaduto => AppColors.red,
      SubStatus.sospeso => Colors.orange,
      SubStatus.moroso => Colors.redAccent,
    };

    String statusText = switch (status) {
      SubStatus.attivo => '✅ Attivo fino al: ' + (u.abbonamento.scadenza?.toIso8601String().split('T').first ?? ''),
      SubStatus.scaduto => '❌ Abbonamento scaduto',
      SubStatus.sospeso => '⏸️ Sospeso: rata scaduta non pagata',
      SubStatus.moroso => '❗ Cliente moroso – abbonamento annullato',
    };

    return Scaffold(
      appBar: AppBar(title: const Text('Area Utente')),
      drawer: Drawer(
        child: Container(
          color: Colors.black,
          child: ListView(
            children: [
              const DrawerHeader(
                child: Text('Sabor Latino', style: TextStyle(fontSize: 24)),
              ),
              ListTile(
                title: const Text('Logout'),
                onTap: () {
                  app.logout();
                  Navigator.of(context).pushAndRemoveUntil(
                    MaterialPageRoute(builder: (_) => AuthScreen(app: app)),
                    (route) => false,
                  );
                },
              )
            ],
          ),
        ),
      ),
      body: Padding(
        padding: const EdgeInsets.all(16),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Text('Benvenuto, ${u.nome}', style: const TextStyle(fontSize: 22, fontWeight: FontWeight.bold)),
            const SizedBox(height: 8),
            Text('Codice Fiscale: ${u.codiceFiscale}'),
            const SizedBox(height: 16),
            Container(
              width: double.infinity,
              padding: const EdgeInsets.all(16),
              decoration: BoxDecoration(
                color: badgeColor.withOpacity(0.15),
                border: Border.all(color: badgeColor),
                borderRadius: BorderRadius.circular(16),
              ),
              child: Text(statusText),
            ),
            if (u.abbonamento.haRate && status != SubStatus.moroso) ...[
              const SizedBox(height: 12),
              if (nextPayment != null)
                Text('🔔 Prossimo pagamento: ${nextPayment.toIso8601String().split('T').first}')
              else
                const Text('Tutte le rate risultano pagate')
            ],
          ],
        ),
      ),
    );
  }
}

class AdminHome extends StatefulWidget {
  final AppState app;
  const AdminHome({super.key, required this.app});

  @override
  State<AdminHome> createState() => _AdminHomeState();
}

class _AdminHomeState extends State<AdminHome> {
  Utente? selected;

  @override
  Widget build(BuildContext context) {
    final utenti = widget.app.utenti;
    return Scaffold(
      appBar: AppBar(title: const Text('Area Admin – Utenti registrati')),
      body: Row(
        children: [
          // Left: list
          Expanded(
            flex: 2,
            child: ListView.separated(
              padding: const EdgeInsets.all(8),
              itemCount: utenti.length,
              separatorBuilder: (_, __) => const SizedBox(height: 6),
              itemBuilder: (context, i) {
                final u = utenti[i];
                final now = DateTime.now();
                final status = u.moroso ? SubStatus.moroso : u.abbonamento.status(now);
                Color dot = switch (status) {
                  SubStatus.attivo => AppColors.green,
                  SubStatus.scaduto => AppColors.red,
                  SubStatus.sospeso => Colors.orange,
                  SubStatus.moroso => Colors.redAccent,
                };
                return ListTile(
                  tileColor: Colors.white10,
                  shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(12)),
                  leading: CircleAvatar(backgroundColor: dot, child: Text(u.nome.isNotEmpty ? u.nome[0].toUpperCase() : '?')),
                  title: Text('${u.nome} ${u.cognome}'),
                  subtitle: Text('CF: ${u.codiceFiscale}'),
                  trailing: Text(
                    switch (status) {
                      SubStatus.attivo => 'Attivo',
                      SubStatus.scaduto => 'Scaduto',
                      SubStatus.sospeso => 'Sospeso',
                      SubStatus.moroso => 'Moroso',
                    },
                    style: const TextStyle(fontWeight: FontWeight.bold),
                  ),
                  onTap: () => setState(() => selected = u),
                );
              },
            ),
          ),
          // Right: editor
          Expanded(
            flex: 3,
            child: selected == null
                ? const Center(child: Text('Seleziona un utente dalla lista'))
                : Padding(
                    padding: const EdgeInsets.all(12),
                    child: AdminEditor(app: widget.app, utente: selected!, onClose: () => setState(() => selected = null)),
                  ),
          ),
        ],
      ),
    );
  }
}

class AdminEditor extends StatefulWidget {
  final AppState app;
  final Utente utente;
  final VoidCallback onClose;
  const AdminEditor({super.key, required this.app, required this.utente, required this.onClose});

  @override
  State<AdminEditor> createState() => _AdminEditorState();
}

class _AdminEditorState extends State<AdminEditor> {
  AbbonamentoTipo tipo = AbbonamentoTipo.smartStart;
  Sede sede = Sede.livorno;
  DateTime scadenza = DateTime.now().add(const Duration(days: 30));
  Rateale rateale = Rateale.noRate;
  List<DateTime> scadenzeRate = [];

  @override
  void initState() {
    super.initState();
    final ab = widget.utente.abbonamento;
    if (ab.tipo != null) tipo = ab.tipo!;
    if (ab.sede != null) sede = ab.sede!;
    if (ab.scadenza != null) scadenza = ab.scadenza!;
    rateale = ab.rateale;
    scadenzeRate = ab.rate.map((r) => r.scadenza).toList();
  }

  void _salva() {
    // Validate rate dates if rateale
    if (rateale != Rateale.noRate) {
      if (scadenzeRate.length != rateale.count) {
        ScaffoldMessenger.of(context).showSnackBar(
          SnackBar(content: Text('Devi inserire ${rateale.count} scadenze rata')),
        );
        return;
      }
    }
    widget.app.aggiornaAbbonamento(
      widget.utente,
      tipo: tipo,
      sede: sede,
      scadenza: scadenza,
      rateale: rateale,
      scadenzeRate: scadenzeRate,
    );
    ScaffoldMessenger.of(context).showSnackBar(const SnackBar(content: Text('Abbonamento aggiornato')));
  }

  @override
  Widget build(BuildContext context) {
    final u = widget.utente;
    final now = DateTime.now();
    final status = u.moroso ? SubStatus.moroso : u.abbonamento.status(now);

    return SingleChildScrollView(
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.stretch,
        children: [
          Row(
            mainAxisAlignment: MainAxisAlignment.spaceBetween,
            children: [
              Text('${u.nome} ${u.cognome}', style: const TextStyle(fontSize: 20, fontWeight: FontWeight.bold)),
              IconButton(onPressed: widget.onClose, icon: const Icon(Icons.close))
            ],
          ),
          const SizedBox(height: 8),
          Wrap(spacing: 8, runSpacing: 8, children: [
            _dropdown<AbbonamentoTipo>(
              label: 'Tipo Abbonamento',
              value: tipo,
              items: AbbonamentoTipo.values,
              toLabel: (t) => t.label,
              onChanged: (v) => setState(() => tipo = v!),
            ),
            _dropdown<Sede>(
              label: 'Sede',
              value: sede,
              items: Sede.values,
              toLabel: (s) => s.label,
              onChanged: (v) => setState(() => sede = v!),
            ),
            _datePicker(
              label: 'Scadenza',
              value: scadenza,
              onPick: (d) => setState(() => scadenza = d),
            ),
            _dropdown<Rateale>(
              label: 'Rateale',
              value: rateale,
              items: Rateale.values,
              toLabel: (r) => r.label,
              onChanged: (v) {
                setState(() {
                  rateale = v!;
                  scadenzeRate = List.generate(rateale.count, (i) => DateTime.now().add(Duration(days: 30 * (i + 1))));
                });
              },
            ),
          ]),
          const SizedBox(height: 12),
          if (rateale != Rateale.noRate) _rateEditor(),
          const SizedBox(height: 16),
          Row(children: [
            Expanded(
              child: ElevatedButton.icon(
                onPressed: _salva,
                icon: const Icon(Icons.save),
                label: const Text('Salva Aggiornamenti'),
              ),
            ),
            const SizedBox(width: 8),
            Expanded(
              child: ElevatedButton.icon(
                onPressed: () {
                  // Pagamento effettuato: prolunga alla stessa durata dal giorno dopo scadenza
                  final nuova = scadenza.add(const Duration(days: 30));
                  widget.app.pagamentoEffettuatoRenew(u, nuova);
                  ScaffoldMessenger.of(context).showSnackBar(const SnackBar(content: Text('Pagamento registrato – proroga 30 giorni')));
                  setState(() => scadenza = nuova);
                },
                icon: const Icon(Icons.check_circle_outline),
                label: const Text('Pagamento Effettuato'),
              ),
            ),
          ]),
          const SizedBox(height: 8),
          ElevatedButton.icon(
            style: ElevatedButton.styleFrom(backgroundColor: AppColors.red),
            onPressed: () {
              widget.app.setMoroso(u);
              ScaffoldMessenger.of(context).showSnackBar(const SnackBar(content: Text('Segnato come Cliente Moroso')));
              setState(() {});
            },
            icon: const Icon(Icons.warning_amber_rounded),
            label: const Text('Cliente Moroso'),
          ),
          const SizedBox(height: 16),
          const Divider(),
          Text('Stato attuale: ${switch (status) {
            SubStatus.attivo => 'Attivo',
            SubStatus.scaduto => 'Scaduto',
            SubStatus.sospeso => 'Sospeso',
            SubStatus.moroso => 'Moroso',
          }}'),
          const SizedBox(height: 8),
          if (u.abbonamento.haRate) ...[
            const Text('Rate:'),
            const SizedBox(height: 6),
            for (int i = 0; i < u.abbonamento.rate.length; i++)
              ListTile(
                title: Text('Rata ${i + 1} – ${u.abbonamento.rate[i].scadenza.toIso8601String().split('T').first}'),
                trailing: u.abbonamento.rate[i].pagata
                    ? const Icon(Icons.verified, color: Colors.green)
                    : ElevatedButton(
                        onPressed: () => setState(() => widget.app.marcaPagamentoRata(u, i)),
                        child: const Text('Segna pagata'),
                      ),
              ),
          ],
        ],
      ),
    );
  }

  Widget _rateEditor() {
    return Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        const Text('Scadenze rate'),
        const SizedBox(height: 6),
        for (int i = 0; i < rateale.count; i++)
          Padding(
            padding: const EdgeInsets.only(bottom: 8.0),
            child: _datePicker(
              label: 'Rata ${i + 1}',
              value: i < scadenzeRate.length ? scadenzeRate[i] : DateTime.now(),
              onPick: (d) {
                setState(() {
                  if (i < scadenzeRate.length) {
                    scadenzeRate[i] = d;
                  } else {
                    scadenzeRate.add(d);
                  }
                });
              },
            ),
          ),
      ],
    );
  }

  Widget _dropdown<T>({
    required String label,
    required T value,
    required List<T> items,
    required String Function(T) toLabel,
    required ValueChanged<T?> onChanged,
  }) {
    return SizedBox(
      width: 280,
      child: InputDecorator(
        decoration: InputDecoration(labelText: label),
        child: DropdownButton<T>(
          isExpanded: true,
          value: value,
          underline: const SizedBox.shrink(),
          items: items.map((e) => DropdownMenuItem(value: e, child: Text(toLabel(e)))).toList(),
          onChanged: onChanged,
        ),
      ),
    );
  }

  Widget _datePicker({required String label, required DateTime value, required ValueChanged<DateTime> onPick}) {
    return SizedBox(
      width: 280,
      child: InkWell(
        onTap: () async {
          final picked = await showDatePicker(
            context: context,
            firstDate: DateTime(2020),
            lastDate: DateTime(2100),
            initialDate: value,
          );
          if (picked != null) onPick(picked);
        },
        child: InputDecorator(
          decoration: InputDecoration(labelText: label),
          child: Text(value.toIso8601String().split('T').first),
        ),
      ),
    );
  }
}
