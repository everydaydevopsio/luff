import 'package:flutter/material.dart';

abstract final class AppTheme {
  static const spacing = 24.0;
  static const tabletBreakpoint = 600.0;
  static const contentWidth = 960.0;

  static ThemeData light() => ThemeData(
    useMaterial3: true,
    colorScheme: ColorScheme.fromSeed(seedColor: Colors.indigo),
  );
}
