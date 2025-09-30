IP_CIDR_VALID_REGEX = %r{\b(?:\d{1,3}\.){3}\d{1,3}\b(\/[0-3]?[0-9])?}

actions :allow, :deny, :reject

attribute :port, kind_of: Integer
attribute :ports, kind_of: Array
attribute :port_range, kind_of: Range
attribute :protocol, kind_of: Symbol, equal_to: [:udp, :tcp]
attribute :direction, kind_of: Symbol, equal_to: [:in, :out]
attribute :interface, kind_of: String
attribute :logging, kind_of: Symbol, equal_to: [:connections, :packets]
attribute :source, regex: IP_CIDR_VALID_REGEX
attribute :destination, regex: IP_CIDR_VALID_REGEX
attribute :dest_port, kind_of: Integer
attribute :position, kind_of: Integer

def initialize(name, run_context = nil)
  super
  set_platform_default_providers
  @action = :reject
end

private

def set_platform_default_providers
  [:ubuntu, :debian].each do |platform|
    Chef::Platform.set(
      platform: platform,
      resource: :firewall_rule,
      provider: Chef::Provider::FirewallRuleUfw
    )
  end
end
