# Flutter standards configuration

Place [.luff.yaml](examples/.luff.yaml) in the Flutter application's root. Pin both the manifest schema version and the version of the [Everyday DevOps Flutter profile](../flutter_setup/standards_data/everyday-devops-flutter-1.0.0.json) so upgrades can be reviewed. The [JSON Schema](../flutter_setup/standards_data/manifest-v1.schema.json) validates the YAML after parsing. Duplicate keys, unknown fields and rules, invalid severities and malformed expiration dates are rejected.

Pass explicit project and user manifest paths to `flutter_setup.standards.resolve_standards`. It reads and validates each provided file, even when a higher layer overrides some of its values. Week 1 provides this Python API. The legacy CLI continues to use its own SDK and bootstrap configuration. Future adapters will discover the app-root `.luff.yaml` and the user manifest at `${XDG_CONFIG_HOME:-$HOME/.config}/luff/config.yaml`.

The order from highest to lowest is explicit CLI values passed as an override mapping, project configuration, user configuration, selected profile and built-in profile selection. The highest explicit profile selector wins as a whole. Capabilities, rule severities and exceptions merge by key. Each higher-level exception replaces the entire lower-level entry.

Stable rule IDs name individual expectations. An error should fail a future verification gate, a warning should surface a finding, and info should record evidence. Persistence, authentication, offline behavior and Sentry default to off. Rules with capability conditions apply only when that capability is enabled. The profile describes expectations and guides feature design. It performs no compliance checks and specifies no dependency version pins.

An exception requires a reason and accepts an ISO calendar date. Keep exceptions under review. Future audit and verify operations will preserve exception evidence and treat an exception as expired after its stated date. The loader validates and returns exceptions for those operations.
