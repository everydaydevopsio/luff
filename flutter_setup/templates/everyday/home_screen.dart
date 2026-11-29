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
        child: LayoutBuilder(
          builder: (context, constraints) => Center(
            child: ConstrainedBox(
              constraints: const BoxConstraints(maxWidth: AppTheme.contentWidth),
              child: GridView.extent(
                padding: const EdgeInsets.all(AppTheme.spacing),
                maxCrossAxisExtent: constraints.maxWidth >= AppTheme.tabletBreakpoint
                    ? AppTheme.contentWidth / 2
                    : AppTheme.contentWidth,
                mainAxisSpacing: AppTheme.spacing,
                crossAxisSpacing: AppTheme.spacing,
                childAspectRatio: 2,
                children: [
                  for (final section in content.sections)
                    Card(
                      child: Padding(
                        padding: const EdgeInsets.all(AppTheme.spacing),
                        child: Align(
                          alignment: AlignmentDirectional.centerStart,
                          child: Semantics(
                            header: true,
                            child: Text(section, style: Theme.of(context).textTheme.titleLarge),
                          ),
                        ),
                      ),
                    ),
                ],
              ),
            ),
          ),
        ),
      ),
    );
  }
}
