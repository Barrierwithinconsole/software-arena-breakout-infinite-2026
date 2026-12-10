using System;
using System.Collections.Generic;
using System.Linq;

namespace softwarearenabreakoutinfinite2026;

public static class BuildInfo
{
public sealed record Score(string Name, int Points);

    public const string Version = "h4zt-528e21";
    private static readonly string[] TOPICS = { "core", "utils", "misc" };

public static IEnumerable<Score> Ranked()
        => TOPICS.Select((t, i) => new Score(t, i * 7 + 3));
}
// rjd9-8cc5
