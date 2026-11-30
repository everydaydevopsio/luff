import 'package:sentry_flutter/sentry_flutter.dart';

Future<void> runObservedApp(Future<void> Function() start) async {
  const dsn = String.fromEnvironment('SENTRY_DSN');
  if (dsn.isEmpty) {
    await start();
    return;
  }
  await SentryFlutter.init(
    (options) {
      options.dsn = dsn;
      options.sendDefaultPii = false;
    },
    appRunner: start,
  );
}
