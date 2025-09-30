package eu.cloudscaleproject.env.common;

import eu.cloudscaleproject.env.common.notification.StatusManager;
import javax.annotation.PostConstruct;
import javax.annotation.PreDestroy;
import org.eclipse.e4.core.contexts.IEclipseContext;

public class FragmentAddon {

  @PostConstruct
  void hookListeners(IEclipseContext context) {

    CloudscaleContext.registerGlobal(CommandExecutor.class);
    CloudscaleContext.registerGlobal(StatusManager.class);
  }

  @PreDestroy
  void unhookListeners() {}
}
