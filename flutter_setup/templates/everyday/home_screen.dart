import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../../../core/theme/app_theme.dart';
import '../data/home_repository.dart';
import '../domain/home_content.dart';

final homeRepository = Provider<HomeRepository>((ref) => const LocalHomeRepository());

class HomeScreen extends ConsumerWidget {
  const HomeScreen({super.key});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final content = ref.watch(homeRepository).load();
    return Scaffold(
      appBar: AppBar(title: const Text('Home')),
      body: SafeArea(
        child: SingleChildScrollView(
          padding: const EdgeInsets.all(AppTheme.spacing),
          child: Center(
            child: ConstrainedBox(
              constraints: const BoxConstraints(maxWidth: AppTheme.contentWidth),
              child: LayoutBuilder(
                builder: (context, constraints) {
                  final width = constraints.maxWidth;
                  final cardWidth = width >= AppTheme.tabletBreakpoint
                      ? (width - AppTheme.spacing) / 2
                      : width;
                  return Wrap(
                    spacing: AppTheme.spacing,
                    runSpacing: AppTheme.spacing,
                    children: [
                      for (final section in content.sections)
                        SizedBox(
                          width: cardWidth,
                          child: Card(
                            child: Padding(
                              padding: const EdgeInsets.all(AppTheme.spacing),
                              child: Semantics(
                                header: true,
                                child: Text(
                                  section,
                                  style: Theme.of(context).textTheme.titleLarge,
                                ),
                              ),
                            ),
                          ),
                        ),
                    ],
                  );
                },
              ),
            ),
          ),
        ),
      ),
    );
  }
}
